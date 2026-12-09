"""(규칙 예외) 재질 키트 — 사용자 제공 이미지 C–G의 소품 재질 × 앱 화면 부품.

- 셰이더: mkshader.py (재질마다 따로 컴파일, 처음 보일 때만). 공유 WebGL 컨텍스트(gl.py GLX) 하나로 그려 칸마다 2D 캔버스로 옮긴다.
- 쉬는 부품은 정지 그림 한 장. 가리키거나 누른 부품만 움직인다. 보이는 칸만 그린다(IntersectionObserver).
- 셰이더가 준비되기 전 · WebGL이 없을 때 · 재질 하나가 컴파일에 실패했을 때는 CSS 정지 음영(낮은 API 대체와 같은 그림)이 보인다.
- 이 파일이 내는 CSS · HTML · JS는 모두 rx 블록 안(셰이더 float 색 · 재질 대체 색).
"""
import html as _h
import json

import credits
import mkshader
from base import L, D, phone, statusbar

RXB, RXE = "/*rx:begin*/", "/*rx:end*/"
HXB, HXE = "<!--rx:begin-->", "<!--rx:end-->"

# ── 재질 17줄 ──
# id: (이름, 셰이더, 변형, 글자색 L 밝은 · D 먹 · T 테마 따라, 무대 바탕 g 회색 스튜디오 · n 남보라 어둠, 움직임, 참고 번호, 영감 · 출처, 특징 셋, 쓰는 곳, AGSL 메모, 대체)
MATS = {
    "ag": ("액체 은", "ag", 0, "T", "g", "sweep", "I6 · U-Y",
           "I6 · E7 · U-Y — 앞 절 「액체 은」과 같은 환경 · 같은 톤 / 기법 T2 · T4 · T6 · T7",
           ("수평선 띠가 비친 어두운 줄", "위 소프트박스의 흰 반사", "가장자리만 옅은 박막 무지개"),
           "조작 부품의 테 · 작은 표식", "AGSL 한 패스(API 33+): 높이장 → 법선 → 환경 함수 반사. 부품 모양은 거리 함수 uniform",
           "회색 세로 그라디언트 + 위 흰 띠(정지)"),
    "au": ("금 액체", "au", 0, "D", "n", "sweep", "U-A",
           "U-A — 《실버 팰리스》 카운트다운 티저의 금 리본 / 기법 T4 · T6 · T7",
           ("금 F0(1 · .77 · .33)의 따뜻한 반사", "어두운 환경에서 테만 빛남", "박막은 금에선 약하게"),
           "강조 한 점(즐겨찾기 · 배지 · 장식 테)", "AGSL 같은 셰이더, F0만 금", "금 세로 그라디언트(정지)"),
    "gls": ("빛나는 유리", "gls", 0, "T", "n", "pulse", "U-B",
            "U-B — 수정 모래시계 속 빛 / 기법 T6 · T7",
            ("겉은 프레넬 반사만", "속 가운데서 올라오는 청백 빛", "가장자리 테 빛"),
            "떠 있는 판 · 진행 · 표식", "AGSL: 반사 + 속 발광(가운데 거리 지수). 흐림 없이 한 패스",
            "반투명 청백 방사 그라디언트(정지)"),
    "vel": ("벨벳", "vel", 0, "L", "n", "press", "U-C",
            "U-C — 남보라 단추 벨벳 소파(다이아몬드 터프팅 · 가장자리 광택) / 기법 T17 · T18 · T19 · T26",
            ("정면은 어둡게 — 결이 빛을 삼킴", "비스듬한 가장자리 · 역광 테가 밝음(sheen)", "단추 둘레 깊은 그늘 · 주름"),
            "서고 패널 · 시트 · 큰 버튼(누르면 쿠션이 꺼짐)",
            "AGSL: Charlie sheen + 감싼 확산. 터프팅은 45° 격자 높이장. 누름 = uniform 하나",
            "남보라 바탕 + 가장자리만 밝은 테(inset 그림자)"),
    "fib": ("크롬 + 발광 섬유", "fib", 0, "T", "g", "leak", "U-D",
            "U-D — 거울 크롬 껍데기 틈 사이로 보이는 청보라 발광 섬유 다발 / 기법 T20 · T6 · T7",
            ("거울 껍데기", "갈라진 틈 속 청보라 섬유 다발", "섬유 결을 따라 가는 줄 하이라이트 · 틈으로 빛이 샘"),
            "진행 · 이어짐(연결선) · 카드 한 줄 틈",
            "AGSL: 크롬 반사 + 축 좌표의 틈 마스크 + Kajiya–Kay 줄 하이라이트. 진행 = 틈 길이 uniform",
            "회색 크롬 + 가운데 청보라 줄(정지)"),
    "mol": ("녹은 리본 크롬", "mol", 0, "T", "g", "sweep", "U-E",
            "U-E — 녹아 소용돌이치는 리본 손잡이 / 기법 T21 · T6 · T7",
            ("윤곽을 따라 흐르는 물결 결", "오목한 곳에 도는 보랏빛", "거울 반사"),
            "장식 테 · 다이얼 · 별", "AGSL: 거리장 등고선 사인 + fbm 비틀기 높이 → 반사",
            "회색 크롬 + 옅은 물결 줄(정지)"),
    "oxi": ("산화 크롬", "oxi", 0, "T", "g", "sweep", "U-E",
            "U-E — 칼날의 얼룩진 산화 · 먹 번짐 / 기법 T21 · T5",
            ("거칠고 어두운 산화 얼룩", "얼룩 둘레 먹 번짐 · 옅은 산화막 색", "남은 거울 면"),
            "오래된 기록 · 보관함 표시(낡음)", "AGSL: 비튼 fbm 마스크로 거칠기 · F0를 섞음",
            "회색 + 어두운 얼룩 반점(정지)"),
    "lns": ("렌즈 유리", "lns", 0, "L", "n", "pulse", "U-F",
            "U-F — 리볼버 총구의 깊은 남보라 렌즈 · 안쪽 고리 / 기법 T6 · T7",
            ("깊은 남보라 유리 몸체", "안쪽 반사 고리 넷", "속에서 올라오는 빛"),
            "다이얼 · 둥근 아이콘 버튼 · 새 단서 표식", "AGSL: 프레넬 반사 + 거리장 등거리 고리 + 가운데 발광",
            "남보라 원 + 동심 고리(정지)"),
    "prl": ("진주", "prl", 0, "D", "g", "sweep", "U-F",
            "U-F — 흰 진주 손잡이 / U-G 「Gradient shell-like texture」 / 기법 T19 · T4 · T23",
            ("흰 몸체 속으로 번지는 빛(감싼 확산)", "보는 각도에 따라 옅은 무지개", "부드러운 넓은 하이라이트"),
            "조작 단추 · 고르기 표시 · 아바타 테", "AGSL: 감싼 확산 + 코사인 팔레트 간섭 + 넓은 하이라이트",
            "분홍기 흰 방사 그라디언트(정지)"),
    "mar": ("대리석", "prl", 1, "D", "g", "sweep", "U-F",
            "U-F — 흰 대리석 손잡이의 회보라 결 / 기법 T21 · T19",
            ("비틀린 결의 회보라 맥", "광택 코팅의 날카로운 점광", "흰 몸체"),
            "확인 창 · 카드 · 시트 바탕(무거운 판)", "AGSL: 영역 비틀기 fbm 맥 + 코팅 반사",
            "흰 바탕 + 회보라 사선 결(정지)"),
    "pat": ("에나멜 가죽", "pat", 0, "L", "n", "sweep", "U-G",
            "U-G — 스케치 시트의 「Patent leather」 메모 / 기법 T19 · T6",
            ("거의 검은 남보라 몸체", "투명 코팅의 날카로운 반사(훑기)", "가장자리 안쪽 바느질 땀"),
            "탭 · 선택 표시 · 검색 막대 · 카드", "AGSL: 바탕 확산 + 투명 코팅 반사 2층, 바느질은 윤곽 길이 좌표",
            "먹색 + 위 흰 반사 띠(정지)"),
    "wng": ("나비 날개", "wng", 0, "L", "n", "shift", "U-G · U-C",
            "U-G 「Butterfly-wing texture」 · U-C 분홍 나방 · 나비 / 기법 T22 · T4",
            ("구조색 — 각도에 따라 파랑 → 보라 → 청록", "엇갈린 줄의 작은 비늘", "날개 맥"),
            "즐겨찾기 별 · 새 단서 · 선택 표시", "AGSL: 비늘 셀 높이 + 보는 각도로 코사인 팔레트 위상 이동",
            "청보라 그라디언트(정지)"),
    "gem": ("보석", "gem", 0, "L", "n", "flash", "U-G",
            "U-G 「Gemstone-like texture」 / 기법 T24 · T27 · T6",
            ("면마다 다른 반사(테이블 · 크라운 · 거들)", "세 파장 굴절 — 불(분산)", "면 모서리 반짝임"),
            "즐겨찾기 별 · 새 단서 · 라디오 · 배지", "AGSL: 면 법선(극좌표 16면) + 굴절률 3개 굴절 + 반사",
            "보라 원뿔 그라디언트(정지)"),
    "nac": ("조개 진주층", "nac", 0, "D", "g", "sweep", "U-G",
            "U-G 「Gradient shell-like texture」 / 기법 T23 · T4 · T5",
            ("자라난 결의 옅은 색띠", "강한 무지개(진주층 간섭)", "새틴 광"),
            "버튼 · 토글 · 확인 창 · 시트", "AGSL: 거리장 등고선 결 + 박막 간섭 팔레트",
            "흰 바탕 + 옅은 무지개 원뿔 그라디언트(정지)"),
    "brd": ("땋은 실", "brd", 0, "T", "n", "sweep", "U-G · U-C",
            "U-G 「Braided threads」 · U-C 단서를 매단 실 / 기법 T20 · T2",
            ("세 가닥이 번갈아 위 · 아래", "꼰 섬유의 가는 하이라이트", "가닥 사이 그늘"),
            "추리 보드 연결선 · 구분선 · 테", "AGSL: 축 좌표의 사인 세 가닥 높이 + Kajiya–Kay",
            "남색 점선(정지)"),
    "mov": ("회중시계 무브먼트(금)", "mov", 0, "D", "g", "sweep", "U-D",
            "U-D — 회중시계 무브먼트(금 톱니 · 별 바퀴) / 기법 T28 · T6 · T7",
            ("제네바 줄무늬 — 줄 방향으로 늘어진 반사", "금 거울 모서리", "톱니 · 바퀴"),
            "다이얼 · 불러오기(톱니가 돎) · 진행", "AGSL: 줄무늬 방향 여러 번 환경 표본(이방 반사)",
            "금 + 사선 줄무늬(정지)"),
    "skt": ("스케치 종이", "skt", 0, "T", "g", "sel", "U-G",
            "U-G — 설계 스케치 시트(회색 모눈 · 먹 윤곽 · 손글씨 주석) / 기법 T25",
            ("회색 모눈 · 굵은 칸", "먹 윤곽 두 줄 · 가장자리 빗금", "고르면 보라 형광"),
            "정보 상자 · 카드 · 확인 창 · 지시선", "AGSL: 모눈 · 윤곽 · 빗금을 거리장으로, 반사 없음(가장 쌈)",
            "회색 모눈(CSS 그라디언트) + 먹 테"),
}
ORDER = ["ag", "au", "gls", "vel", "fib", "mol", "oxi", "lns", "prl", "mar", "pat", "wng", "gem", "nac", "brd", "mov", "skt"]

# ── 컴포넌트 23열 ── id: (이름, 묶음, 쓰는 곳, 칸 너비 · 높이, 자세히 너비 · 높이, 글)
COMPS = {
    "btn": ("큰 버튼", "ctrl", "새 사건 · 저장 같은 주 동작", 112, 40, 200, 52, '<span class="mkt">사건 열기</span>'),
    "pill": ("알약 버튼", "ctrl", "보조 동작 · 거르기 칩", 84, 30, 128, 40, '<span class="mkt">단서</span>'),
    "ibtn": ("아이콘 버튼", "ctrl", "위 막대 · 떠 있는 + 단추", 40, 40, 56, 56, '<span class="mkt"><svg viewBox="0 0 24 24"><path d="M12 6v12M6 12h12"/></svg></span>'),
    "tog": ("토글", "ctrl", "설정 켜고 끄기", 52, 28, 64, 34, ""),
    "chk": ("체크", "ctrl", "여러 개 고르기", 26, 26, 32, 32, '<span class="mkt mkck"><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9"/></svg></span>'),
    "rad": ("라디오", "ctrl", "하나 고르기", 26, 26, 32, 32, ""),
    "tab": ("선택 표시", "ctrl", "탭 · 아래 목적지의 고른 칸", 108, 24, 192, 30, '<span class="mkt"><b>사건</b><b>인물</b><b>단서</b></span>'),
    "srch": ("검색 막대", "surf", "단서 · 문서 찾기", 112, 32, 260, 44, '<span class="mkt"><svg viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="5.5"/><path d="M15 15l4.5 4.5"/></svg>단서 찾기</span>'),
    "card": ("카드", "surf", "사건 · 문서 카드, 서고 패널", 112, 70, 240, 140, '<span class="mkt"><b>증언 · 2번</b><small>밤 11시 40분 · 서재</small></span>'),
    "sheet": ("시트", "surf", "아래에서 올라오는 시트", 112, 64, 260, 150, '<span class="mkt"><i class="mkhd"></i><b>서고</b></span>'),
    "dlg": ("확인 창 바탕", "surf", "지우기 · 나가기 확인", 112, 72, 240, 136, '<span class="mkt"><b>단서를 지울까요?</b><small>되돌릴 수 있어요</small></span>'),
    "prog": ("진행", "ind", "불러오기 · 내보내기 진행", 100, 8, 220, 10, ""),
    "load": ("불러오기", "ind", "기다림 표시", 36, 36, 48, 48, ""),
    "star": ("즐겨찾기 별", "ind", "즐겨찾기", 30, 30, 40, 40, ""),
    "clue": ("새 단서 표식", "ind", "새로 들어온 단서 점", 16, 16, 20, 20, ""),
    "badge": ("배지", "ind", "안 읽은 수 · 단계", 30, 20, 36, 24, '<span class="mkt">3</span>'),
    "div": ("구분선", "line", "목록 사이 · 머리 아래", 100, 6, 220, 8, ""),
    "link": ("연결선", "line", "추리 보드 단서 잇기", 104, 20, 220, 24, ""),
    "dial": ("다이얼(시점)", "orn", "시점 · 때 고르기", 60, 60, 96, 96, '<span class="mkt mkdt"><svg viewBox="0 0 100 100">' + "".join(
        f'<path d="M50 {7 if i % 3 == 0 else 9}V{13 if i % 3 == 0 else 12}" transform="rotate({i * 30} 50 50)"/>' for i in range(12)) + "</svg></span>"),
    "corner": ("모서리 장식", "orn", "카드 · 표지 모서리", 40, 40, 56, 56, ""),
    "lead": ("지시선 + 주석", "line", "그림 위 설명 · 도움말", 104, 40, 180, 56, '<span class="mkt mknote">지문 · 2번</span>'),
    "frame": ("프레임", "orn", "그림 · 증거 사진 틀", 100, 66, 180, 120, ""),
    "ava": ("아바타 테", "orn", "인물 얼굴 테 · 화자", 44, 44, 64, 64, '<span class="mkt mkface"></span>'),
}
CORDER = ["btn", "pill", "ibtn", "tog", "chk", "rad", "tab", "srch", "card", "sheet", "dlg", "prog", "load", "star", "clue", "badge",
          "div", "link", "lead", "dial", "corner", "frame", "ava"]
CAT = {"ctrl": "조작", "surf": "바탕", "ind": "표시", "line": "선", "orn": "장식"}

# ── 어디를 채우나(맞는 칸) · 빈 칸 이유(부품 이름 먼저, 없으면 묶음) ──
FIT = {
    "ag": ("btn pill ibtn tog chk rad tab prog load star clue badge div lead dial corner frame ava",
           {"surf": "넓은 거울 면은 글 대비가 깨짐 — 테 · 표식에만", "link": "연결선은 땋은 실 · 발광 섬유가 맡음"}),
    "au": ("pill ibtn tog chk rad star clue badge div corner frame ava dial",
           {"btn": "금은 강조 한 점 — 늘 보이는 주 동작엔 과함", "tab": "늘 보이는 선택 표시에 금은 과함", "surf": "넓은 금 면은 브리프 0절(광택) 정면 위반",
            "prog": "기다림에 금을 쓰면 보상 순간과 헷갈림", "load": "기다림에 금을 쓰면 보상 순간과 헷갈림", "line": "가는 금선은 앞 절 금 자막 선(M1)이 맡음"}),
    "gls": ("btn pill ibtn tog tab prog load clue badge card dlg",
            {"chk": "작은 칸은 속 빛이 번져 표시가 흐림", "rad": "작은 칸은 속 빛이 번져 표시가 흐림", "srch": "입력 바탕은 서리유리 절(나)이 맡음",
             "sheet": "넓은 바탕은 서리유리 절(나)이 맡음", "star": "별은 보석 · 금이 더 또렷", "line": "가는 선은 빛이 퍼져 선이 안 보임", "orn": "테 · 장식은 금속이 맡음"}),
    "vel": ("btn pill ibtn tog card sheet dlg srch",
            {"ctrl": "작은 정밀 표시 — 천 결이 뭉개짐", "ind": "천은 진행 · 새 소식 같은 상태 뜻을 못 냄", "line": "가는 선 — 결 · 터프팅이 2px 안에서 안 보임",
             "orn": "딱딱한 장식은 금속 · 실이 맡음", "ava": "가는 테에서 결 · 광택이 안 보여 남색 테와 같아짐"}),
    "fib": ("btn pill tog prog tab div link card",
            {"ctrl": "틈이 들어갈 너비가 모자람", "surf": "빛이 새는 틈이 글을 가림", "ind": "작은 표식 — 틈 · 섬유가 점 하나로 뭉개짐",
             "lead": "지시선은 은이 맡음 — 빛은 이어짐 · 진행에만", "orn": "장식에 빛을 쓰면 주의를 뺏음"}),
    "mol": ("btn pill ibtn star dial",
            {"ctrl": "물결 결이 작은 상태 표시와 겹쳐 흐림", "surf": "넓은 거울 면은 글 대비가 깨짐", "ind": "녹은 결이 진행 · 숫자를 흐림", "line": "가는 선에서 리본 결이 안 보임", "orn": "가는 테에서 리본 결이 안 보여 은 테와 같아짐"}),
    "oxi": ("btn pill ibtn card badge",
            {"ctrl": "얼룩이 상태 표시처럼 보여 헷갈림", "surf": "얼룩 위 글 대비가 고르지 않음", "ind": "산화 = 낡음 — 새 소식 · 진행 뜻과 반대",
             "line": "가는 선에서 얼룩이 안 보임", "orn": "가는 테에서 얼룩이 안 보여 은 테와 같아짐", "dial": "다이얼은 녹은 크롬 · 금 무브먼트가 맡음"}),
    "lns": ("ibtn rad tog clue dial",
            {"btn": "길쭉한 렌즈는 안쪽 고리가 찌그러짐", "pill": "길쭉한 렌즈는 안쪽 고리가 찌그러짐", "tab": "길쭉한 렌즈는 안쪽 고리가 찌그러짐",
             "chk": "네모 렌즈 — 고리가 어색", "surf": "깊은 유리 바탕 위 글이 가라앉음", "ind": "고리는 둥근 단추 크기에서만 읽힘",
             "line": "가는 선은 유리 깊이가 안 보임", "orn": "테 모양엔 렌즈 몸체가 없음"}),
    "prl": ("btn pill ibtn tog chk rad clue badge",
            {"tab": "흰 진주 표시는 밝은 바탕에서 안 보임", "surf": "넓은 흰 판은 대리석이 맡음", "ind": "진주는 정지한 보석 — 움직이는 표시에 안 맞음",
             "line": "가는 선에서 진주 광이 안 보임", "orn": "장식 테는 대리석 · 금속이 맡음"}),
    "mar": ("btn card dlg sheet badge",
            {"ctrl": "결이 작은 표시를 어지럽힘", "srch": "결 위 입력 글자가 흐림", "ind": "무겁고 정지한 재질 — 진행 · 새 소식에 안 맞음",
             "line": "가는 선에서 결이 안 보임", "orn": "가는 테 · 둥근 장식에서 결이 안 보임"}),
    "pat": ("btn pill ibtn tog tab srch card sheet badge",
            {"chk": "작은 칸에서 바느질 · 코팅 반사가 안 보임", "rad": "작은 칸에서 바느질 · 코팅 반사가 안 보임", "dlg": "확인 창은 대리석 · 진주가 맡음(검은 판은 무거움)",
             "ind": "검은 코팅은 상태 색을 먹어버림", "line": "가는 선에서 코팅 반사가 안 보임", "orn": "가죽 장식은 장르상 어색"}),
    "wng": ("btn ibtn star clue tab card badge",
            {"ctrl": "색이 각도로 바뀌어 켬 · 끔 뜻이 흐림", "srch": "비늘 위 입력 글자가 흐림", "sheet": "넓은 무지개 면은 과함", "dlg": "확인 창에 무지개는 과함",
             "prog": "색 변화가 진행으로 오해됨", "load": "색 변화가 진행으로 오해됨", "line": "가는 선에서 비늘이 안 보임", "orn": "장식 테는 금속 · 실이 맡음"}),
    "gem": ("ibtn rad star clue badge",
            {"ctrl": "면 깎은 보석은 둥근 작은 모양에만", "surf": "넓은 면 — 굴절 무늬가 글을 가림", "prog": "길쭉한 보석은 면이 안 읽힘", "load": "길쭉한 보석은 면이 안 읽힘",
             "line": "가는 선 — 면이 안 보임", "orn": "테 모양엔 보석 몸체가 없음"}),
    "nac": ("btn pill ibtn chk rad tog card dlg sheet clue badge",
            {"tab": "흰 표시는 밝은 바탕에서 안 보임", "srch": "결 위 입력 글자가 흐림", "ind": "새틴 광은 정지한 바탕에 맞음",
             "line": "가는 선에서 진주층 결이 안 보임", "orn": "가는 테에서 무지개가 안 보여 회색 테와 같아짐"}),
    "brd": ("div link tab frame ava",
            {"ctrl": "실은 누를 면이 없음", "surf": "실은 바탕이 될 수 없음", "ind": "실은 상태 뜻을 못 냄",
             "lead": "꺾인 지시선은 가닥이 꺾여 끊김 — 은이 맡음", "dial": "실 다이얼은 어색", "corner": "꺾인 모서리에서 가닥이 끊김"}),
    "mov": ("dial load prog card frame corner badge star",
            {"ctrl": "줄무늬 금은 누르는 부품보다 기계 장식에 맞음", "surf": "줄무늬 판 위 글 대비가 고르지 않음", "clue": "작은 점에서 줄무늬가 안 보임",
             "line": "가는 선에서 줄무늬가 안 보임", "ava": "얼굴 테에 기계 금은 과함"}),
    "skt": ("btn pill chk rad tab srch card sheet dlg div lead corner frame",
            {"ibtn": "종이 단추는 아이콘만 있으면 안 읽힘", "tog": "종이 토글은 켬 · 끔 대비가 약함", "ind": "종이는 움직이는 표시에 안 맞음 — 손글씨 주석이 맡음",
             "link": "연결선은 실이 맡음", "dial": "다이얼은 금 무브먼트가 맡음", "ava": "얼굴 테는 진주 · 은이 맡음"}),
}


def fits(m):
    return set(FIT[m][0].split())


def reason(m, c):
    r = FIT[m][1]
    return r.get(c) or r.get(COMPS[c][1]) or "—"


def count():
    return sum(len(fits(m)) for m in ORDER)


# ── 재질 특징 표(research · 페이지 공용) ──
FEAT = [
    ("벨벳", "U-C", "결(파일)이 서 있어 정면은 빛을 삼키고, 비스듬히 보거나 역광일 때 가장자리가 밝은 테(sheen). 결 방향이 바뀌면 밝고 어두움이 뒤집힘. 단추 터프팅 둘레는 깊은 그늘 · 주름",
     "Charlie sheen 분포 + Neubelt 가림 + 감싼 확산, 결 방향 잡음, 45° 격자 단추 높이장, 누르면 쿠션 꺼짐", "T17 · T18 · T19 · T26"),
    ("크롬 + 발광 섬유", "U-D", "거울 껍데기(스튜디오 회색 반사) 틈 사이로 반투명 청보라 섬유 다발, 섬유 방향 줄 하이라이트, 틈 둘레로 빛이 샘",
     "크롬 반사 + 축 좌표 틈 마스크 + Kajiya–Kay 줄 하이라이트 + 틈 바깥 발광 감쇠, 진행 = 틈 길이", "T20 · T6 · T7"),
    ("녹은 리본 크롬", "U-E", "소용돌이치며 녹아 흐르는 리본 손잡이, 오목한 곳에 보랏빛 굴절, 칼날 속 보라 반사",
     "거리장 등고선 사인 + fbm 비틀기 높이 → 반사, 오목한 곳 보라 곱", "T21 · T6"),
    ("산화 크롬", "U-E", "얼룩덜룩한 산화 · 먹 번짐, 거칠어진 면은 반사가 흐림",
     "영역 비틀기 fbm 마스크로 거칠기(흐린 환경) · F0 섞기, 얼룩 둘레 어둡게", "T21 · T5"),
    ("렌즈 유리", "U-F", "팔각 총구 속 깊은 남보라 렌즈, 안쪽 반사 고리, 속 파란 전기 빛",
     "프레넬 반사 + 깊은 몸체 + 거리장 등거리 고리 넷 + 가운데 발광", "T6 · T7"),
    ("진주", "U-F · U-G", "흰 몸체 속으로 번지는 빛, 각도 따라 옅은 무지개(진주층), 부드러운 넓은 하이라이트",
     "감싼 확산(빛이 안으로 번짐 근사) + 코사인 팔레트 간섭 + 넓은 블린 퐁", "T19 · T4 · T23"),
    ("대리석", "U-F", "흰 바탕에 비틀린 회보라 맥, 광택 코팅의 날카로운 점광",
     "IQ 영역 비틀기로 맥 + 코팅 반사 + 좁은 하이라이트", "T21 · T19"),
    ("에나멜 가죽", "U-G", "아주 매끈한 검은 면 위 날카로운 반사, 바느질",
     "바탕 확산 + 투명 코팅 2층(F0 .05), 윤곽 길이 좌표로 바느질 땀 · 홈", "T19 · T6"),
    ("나비 날개", "U-G · U-C", "보는 각도로 색이 바뀌는 구조색, 엇갈린 비늘, 날개 맥",
     "비늘 셀 높이장 + 각도 · 비늘 기울기로 코사인 팔레트 위상 이동(다층 간섭 근사)", "T22 · T4"),
    ("보석", "U-G", "면마다 다른 반사, 굴절과 분산(불), 면 모서리 반짝임",
     "극좌표 16면 법선(테이블 · 크라운 · 거들) + 굴절률 2.40 · 2.42 · 2.45 세 번 굴절 + 반사", "T24 · T27 · T6"),
    ("조개 진주층", "U-G", "결이 자라난 색띠, 강한 무지개, 새틴 광",
     "거리장 등고선 결 + 박막 간섭 팔레트(각도)", "T23 · T4 · T5"),
    ("땋은 실", "U-G · U-C", "세 가닥 꼬임, 섬유 하이라이트, 가닥 사이 그늘. 단서를 매단 실",
     "축 좌표 사인 세 가닥(위상 120°) 높이 + Kajiya–Kay 섬유 하이라이트, 가닥 밖은 투명", "T20 · T2"),
    ("회중시계 무브먼트", "U-D", "금 톱니 · 별 바퀴, 제네바 줄무늬의 가는 선 반사",
     "줄무늬 방향으로 환경 다섯 번 표본(이방 반사) + 금 F0 + 모서리 거울", "T28 · T6"),
    ("스케치 종이", "U-G", "회색 모눈 종이, 왼쪽 자 눈금, 꽃 모서리 장식, 점선 머리 줄, 세리프 제목 + 손글씨 주석과 지시선, 테이프",
     "모눈 · 윤곽 두 줄 · 빗금을 셰이더로, 자 눈금 · 꽃 장식(직접 그림) · 손글씨 주석은 DOM", "T25"),
]


def feat_html():
    rows = "".join(f'<tr><td><b>{a}</b></td><td class="n">{b}</td><td>{_h.escape(c)}</td><td>{_h.escape(d)}</td><td class="n">{e}</td></tr>' for a, b, c, d, e in FEAT)
    return ('<div class="scroll"><table class="mt" style="min-width:980px"><thead><tr><th>재질</th><th>참고</th><th>광학 · 재질 특징(참고 그림에서 본 것)</th>'
            f'<th>셰이더에서 한 것</th><th>기법</th></tr></thead><tbody>{rows}</tbody></table></div>')


def feat_md():
    out = ["| 재질 | 참고 | 광학 · 재질 특징 | 셰이더에서 한 것 | 기법 |", "| --- | --- | --- | --- | --- |"]
    out += [f"| {a} | {b} | {c} | {d} | {e} |" for a, b, c, d, e in FEAT]
    return "\n".join(out)


# ── 부품 HTML ──
def el(m, c, w=None, h=None, st="", cls="", style=""):
    cm = COMPS[c]
    w = w or cm[3]
    h = h or cm[4]
    return (f'<span class="mke {cls}" data-m="{m}" data-c="{c}" data-tx="{MATS[m][3]}"{(" data-st=" + chr(34) + st + chr(34)) if st else ""} '
            f'style="width:{w}px;height:{h}px;{style}"><i class="mkf"></i><canvas aria-hidden="true"></canvas>{cm[7]}</span>')


DEF_ST = {"tog": "y", "chk": "y", "rad": "y"}


def grid_html():
    head = '<th class="mkc0">재질 \\ 부품</th>' + "".join(f'<th data-c="{c}"><b>{COMPS[c][0]}</b><small>{CAT[COMPS[c][1]]}</small></th>' for c in CORDER)
    rows = []
    for m in ORDER:
        mm = MATS[m]
        cells = []
        for c in CORDER:
            if c in fits(m):
                cells.append(f'<td data-c="{c}"><button type="button" class="mkcell" data-m="{m}" data-c="{c}" aria-label="{mm[0]} {COMPS[c][0]} 자세히">'
                             f'{el(m, c, st=DEF_ST.get(c, ""), cls="mini")}</button></td>')
            else:
                cells.append(f'<td data-c="{c}" class="mkx"><span>{_h.escape(reason(m, c))}</span></td>')
        rows.append(f'<tr data-m="{m}"><th class="mkc0"><b>{mm[0]}</b><small>{mm[6]} · {len(fits(m))}칸</small></th>{"".join(cells)}</tr>')
    return f'<div class="mkgw"><table class="mkgrid"><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'


def chips_html():
    mat = '<button type="button" class="mkch" data-f="m:" aria-pressed="true">모든 재질</button>' + "".join(
        f'<button type="button" class="mkch" data-f="m:{m}" aria-pressed="false">{MATS[m][0]}</button>' for m in ORDER)
    com = '<button type="button" class="mkch" data-f="c:" aria-pressed="true">모든 부품</button>' + "".join(
        f'<button type="button" class="mkch" data-f="c:{k}" aria-pressed="false">{v}</button>' for k, v in CAT.items()) + "".join(
        f'<button type="button" class="mkch" data-f="c:{c}" aria-pressed="false">{COMPS[c][0]}</button>' for c in CORDER)
    th = ('<button type="button" class="mkch" data-f="t:lt" aria-pressed="true">밝게</button>'
          '<button type="button" class="mkch" data-f="t:dk" aria-pressed="false">어둡게</button>'
          '<button type="button" class="mkch" data-f="rm" aria-pressed="false">동작 줄이기</button>'
          '<button type="button" class="mkch" data-f="empty" aria-pressed="true">빈 칸 이유 보기</button>')
    return (f'<div class="mkfil"><div class="mkfr"><span>재질</span><div>{mat}</div></div><div class="mkfr"><span>부품</span><div>{com}</div></div>'
            f'<div class="mkfr"><span>보기</span><div>{th}</div></div></div>')


# ── 조합 예(폰) ──
FLOWER = ('<svg class="mkflw" viewBox="0 0 60 60" aria-hidden="true"><g fill="none" stroke-width="1.1" stroke-linecap="round">'
          '<path d="M4 56V20Q4 4 20 4h36"/><path d="M10 56V24Q10 10 24 10h32" stroke-dasharray="1 3"/>'
          '<path d="M18 18q-7-9 0-13q7 4 0 13zM18 18q9-7 13 0q-4 7-13 0zM18 18q7 9 0 13q-7-4 0-13zM18 18q-9 7-13 0q4-7 13 0z"/>'
          '<circle cx="18" cy="18" r="2.2"/><path d="M31 18h8M18 31v8"/></g></svg>')


def combo_library(th):
    rows = "".join(f'<div class="mkrow"><span><b>{t}</b><small>{s}</small></span>{el("gem", "star", 22, 22, st=("y" if i < 2 else ""))}</div>'
                   for i, (t, s) in enumerate((("유리등 항로 살인 사건", "단서 14 · 어제"), ("붉은 등대 실종", "단서 9 · 3일 전"), ("항구 창고 화재", "단서 3 · 지난주"), ("등대지기의 편지", "단서 1 · 지난달"))))
    inner = (f'<div class="mkph mklib">'
             f'<div class="mkbar"><b class="serif">서고</b>{el("pat", "ibtn", 34, 34)}</div>'
             f'<div class="mktabs">{el("pat", "tab", 252, 28)}</div>'
             f'<div class="mkpanel">{el("vel", "card", 260, 300, cls="bare")}<div class="mkpin">{rows}</div></div>'
             f'<div class="mkacts">{el("prl", "btn", 150, 44)}{el("prl", "pill", 96, 40)}</div>'
             f'{el("pat", "srch", 260, 42)}</div>')
    return phone(inner, th)


def combo_sketch(th):
    inner = (f'<div class="mkph mkskt"><i class="mkruler"></i>{FLOWER}'
             f'<div class="mkhead"><b class="serif">증거 · 회중시계</b><i class="mkdots"></i><small>사건 03 · 2층 서재</small></div>'
             f'<div class="mkfig">{el("mov", "dial", 112, 112)}'
             f'<span class="mkhn" style="left:150px;top:14px">태엽이 멈춘 시각</span>{el("ag", "lead", 94, 34, cls="mkl1")}'
             f'<span class="mkhn" style="left:150px;top:92px">긁힌 자국 셋</span>{el("ag", "lead", 94, 34, cls="mkl2")}</div>'
             f'<div class="mkinfo">{el("skt", "card", 260, 176, cls="bare")}<div class="mkpin">'
             f'<dl><dt>발견</dt><dd>2층 서재 책상 서랍</dd><dt>때</dt><dd>밤 11시 40분</dd><dt>이어진 단서</dt><dd>찢긴 편지 · 열쇠</dd></dl>'
             f'<span class="mkhn mkhn2">← 시계가 늦게 감김?</span></div></div>'
             f'<i class="mktape"></i>'
             f'<div class="mkacts">{el("skt", "btn", 150, 42)}{el("skt", "chk", 28, 28, st="y")}<span class="mksm">확인함</span></div></div>')
    return phone(inner, th)


def combo_board(th):
    notes = [(12, 34, "찢긴 편지"), (148, 84, "회중시계"), (22, 236, "항구 창고"), (150, 300, "붉은 등대")]
    pins = [(n[0] + 46, n[1] + 6) for n in notes]
    links = ""
    for a, b in ((0, 1), (0, 2), (1, 3), (2, 3)):
        (x1, y1), (x2, y2) = pins[a], pins[b]
        import math
        L_ = math.hypot(x2 - x1, y2 - y1)
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        links += el("brd", "link", round(L_), 16, cls="mklk", style=f"left:{x1}px;top:{y1 - 8}px;transform:rotate({ang:.2f}deg)")
    cards = "".join(f'<div class="mknt" style="left:{x}px;top:{y}px">{el("skt", "card", 92, 58, cls="bare")}<span class="mkpin2"><b>{t}</b></span></div>' for x, y, t in notes)
    clues = "".join(el("lns", "clue", 18, 18, cls="mkpn", style=f"left:{x - 9}px;top:{y - 9}px") for x, y in pins)
    inner = (f'<div class="mkph mkbd"><div class="mkbar"><b class="serif">추리 보드</b>{el("au", "star", 26, 26, st="y")}</div>'
             f'<div class="mkboard">{links}{cards}{clues}</div>'
             f'<div class="mkload"><small>단서를 잇는 중 · 3 / 5</small>{el("fib", "prog", 256, 10)}</div></div>')
    return phone(inner, th)


def combo_dialog(th):
    inner = (f'<div class="mkph mkdl"><div class="mkbar"><b class="serif">단서 · 찢긴 편지</b></div>'
             f'<div class="mkbg"><p>밤 11시 40분, 2층 서재 책상 서랍에서 나온 편지. 아래쪽 반이 찢겨 있고 남은 글은 「… 등대가 꺼지기 전에」.</p>{el("skt", "card", 260, 120, cls="bare")}<p>이어진 단서 · 회중시계 · 열쇠</p></div>'
             f'<div class="mkdim"></div><div class="mkdlg">{el("mar", "dlg", 256, 190, cls="bare")}'
             f'{el("mov", "corner", 30, 30, cls="mkco1")}{el("mov", "corner", 30, 30, cls="mkco2")}'
             f'<div class="mkpin"><b class="serif">이 단서를 지울까요?</b><p>추리 보드의 연결선 둘도 함께 지워져요. 30일 안에 되살릴 수 있어요.</p>'
             f'<div class="mkacts">{el("nac", "pill", 100, 40)}{el("nac", "btn", 116, 40)}</div></div></div></div>')
    return phone(inner, th)


COMBOS = [
    ("서고 — 벨벳 패널", "벨벳 서고 패널 + 에나멜 탭 · 아이콘 · 검색 + 보석 즐겨찾기 별 + 진주 버튼", combo_library, "U-C · U-G · U-F"),
    ("스케치 정보 상자", "스케치 종이 정보 상자 + 은 지시선 · 손글씨 주석 + 금 무브먼트 다이얼 + 직접 그린 꽃 모서리 · 자 눈금 · 테이프", combo_sketch, "U-G · U-D"),
    ("추리 보드", "종이 메모 + 땋은 실 연결선 + 렌즈 핀 + 크롬 발광 섬유 진행 + 금 별", combo_board, "U-C · U-G · U-F · U-D"),
    ("확인 창", "대리석 확인 창 + 진주층 버튼 + 금 무브먼트 모서리", combo_dialog, "U-F · U-G · U-D"),
]


def combos_html():
    out = []
    for name, desc, fn, src in COMBOS:
        out.append(f'<div class="mkcb"><h4 class="serif">{name}</h4><p>{desc}</p><div class="mkcbp">{fn("lt")}{fn("dk")}</div>'
                   f'<p class="insp"><b>영감 · 출처</b> {src} — 재질 특징만, 그림 · 소품 모양은 직접 만듦</p></div>')
    return '<div class="mkcbs">' + "".join(out) + "</div>"


def detail_shell():
    return ('<div class="mkd" id="mkDetail" aria-live="polite">'
            '<div class="mkst" id="mkStage"><canvas aria-hidden="true"></canvas><i class="mkstfb"></i>'
            '<div class="hud"><i class="c c1"></i><i class="c c2"></i><i class="c c3"></i><i class="c c4"></i>'
            '<span class="t tl"><b id="mkStN">재질</b><br><span id="mkStC"></span></span>'
            '<span class="t bl" id="mkStB"></span><span class="t br" id="mkStMs"></span></div>'
            '<svg class="mknotes" id="mkNotes" aria-hidden="true"></svg><div class="mknl" id="mkNl"></div>'
            '<div class="mkstb"><button type="button" class="play" data-mk="bg" aria-pressed="false">회색 스튜디오</button>'
            '<button type="button" class="play" data-mk="play">움직임 재생</button></div></div>'
            '<div class="mkinf" id="mkInf"></div></div>')


def section(medal):
    n = count()
    return f"""<section class="blk" id="kit"><div class="rxh"><h2 class="sh2">재질 키트 — 소품 재질 × 화면 부품</h2><span class="rx">(규칙 예외)</span></div><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="rxwhy">걸리는 규칙: 0절 1(광택 · 반사) · 2(넓은 면의 색) · 3(발광) — 무지개 · 금 · 청보라 발광은 팔레트 밖. 사용자 허락(2026-12-09)으로 시안에만 둡니다. 어느 재질을 앱에 넣을지는 확인을 받고 정합니다.</p>
<p class="note">사용자가 준 그림 C–G(《실버 팰리스》 키 아트 · 소품 설정화)에서 <b>재질 · 광학 특징만</b> 가져와, 앱 화면 부품에 입힌 <b>요소 모음</b>입니다. 캐릭터 · 무기 · 소품의 모양은 따라 만들지 않았습니다. 재질 {len(ORDER)}줄 × 부품 {len(CORDER)}열 중 <b>{n}칸</b>을 채웠고, 빈 칸에는 왜 안 맞는지 한 줄을 적었습니다. 칸을 누르면 아래에 큰 무대 · 라이트 / 다크 · 다섯 상태 · 비용이 열립니다. 칸 위에 올리면 그 부품만 움직입니다(쉬는 칸은 정지 그림).</p>
{HXB}
{chips_html()}
{grid_html()}
{detail_shell()}
<h3 class="serif" style="font-size:20px;margin:26px 0 6px">조합 예</h3>
<p class="note">키트 요소를 섞어 쓴 화면 넷, 라이트 · 다크. 글이 올라가는 넓은 면은 결이 고른 재질(벨벳 · 대리석 · 스케치 종이)만, 반짝이는 재질은 작은 표식에만 썼습니다.</p>
{combos_html()}
<h3 class="serif" style="font-size:20px;margin:26px 0 6px">재질 특징 — 참고 그림에서 본 것 → 셰이더</h3>
{feat_html()}
<h3 class="serif" style="font-size:20px;margin:26px 0 6px">비용</h3>
<p class="note">이 기기에서 잰 값(따뜻해진 뒤, 칸 하나 = 한 번 그리기 + 2D로 옮기기). 큰 무대는 픽셀 예산 40만 px. <button type="button" class="play" data-mk="cost">지금 다시 재기</button></p>
<div class="scroll"><table class="mt" id="mkCost"><thead><tr><th>재질</th><th>컴파일</th><th>작은 칸(평균)</th><th>자세히 칸</th><th>큰 무대</th></tr></thead><tbody></tbody></table></div>
{HXE}
<p class="insp"><b>영감 · 출처</b> U-C · U-D · U-E · U-F · U-G(사용자 제공 그림, © Elementa) — 재질 · 광학 · 배치 특징만 / 기법 T17–T28 · T2 · T4 · T5 · T6 · T7. 셰이더는 모두 직접 썼고 출처는 코드 주석에도 적었습니다.</p>
</section>"""


def _js_data():
    ma = {k: {"n": v[0], "k": v[1], "v": v[2], "tx": v[3], "bg": v[4], "mo": v[5], "ref": v[6], "ins": v[7], "ft": list(v[8]), "use": v[9], "ag": v[10], "fb": v[11],
              "fit": sorted(fits(k))} for k, v in MATS.items()}
    co = {k: {"n": v[0], "cat": v[1], "use": v[2], "w": v[5], "h": v[6], "lab": v[7]} for k, v in COMPS.items()}
    return json.dumps(ma, ensure_ascii=False), json.dumps(co, ensure_ascii=False)


JS = r"""
const MK = (() => {
  if (typeof GLX === 'undefined' || !GLX) return null;
  const MA = __MA__, CO = __CO__, T = __TOK__, ORD = __ORD__;
  const rmOn = () => document.body.classList.contains('rm') || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ease = (t) => 1 - Math.pow(1 - t, 3);
  const PAD = 10; let measUntil = 0;
  // 부품(liquid 셰이더의 part 형식) — r · k(종류 …) · q(두께 W, 부드러운 합 k, 글자 면, 위에 얹음)
  const PT = (r, k, q) => ({ r, k, q });
  // 모서리 반지름 ≥ 둥근 두께(아니면 상자 거리장의 대각선 이음매가 모서리에 보임)
  const BOX = (cx, cy, hw, hh, rad, W, sq = 0, top = 0, sm = 0) => PT([cx, cy, hw, hh], [1, Math.min(Math.max(rad, W), hw, hh), sq, 0], [W, sm, 0, top]);
  const RING = (cx, cy, hw, hh, rad, th, W) => PT([cx, cy, hw, hh], [2, rad, th, 0], [W, 0, 0, 0]);
  const CIR = (cx, cy, r, W, top = 0, sm = 0) => PT([cx, cy, Math.max(r, .01), 0], [3, 0, 0, 0], [W, sm, 0, top]);
  const SEG = (ax, ay, bx, by, ra, rb, W, top = 0, sm = 0) => PT([ax, ay, bx, by], [4, ra, rb, 0], [W, sm, 0, top]);
  const STAR = (cx, cy, R, m, rnd, W) => PT([cx, cy, R, 0], [5, m, rnd, 0], [W, 0, 0, 0]);
  const lw = (m) => (m === 'brd' ? 4.6 : m === 'fib' ? 3 : m === 'skt' ? 1.3 : 1.7);
  const MET = { ag: 1, au: 1, mol: 1, oxi: 1, fib: 1, gls: 1, prl: 1, nac: 1 };   // 거울 · 광택 재질은 단추 전체를 둥글게(평평한 면이 흰 벽만 비추지 않게)
  const bev = (m, h, surf) => (m === 'skt' ? Math.min(2.4, h * .2) : m === 'vel' ? Math.min(h * .4, 18) : surf ? (MET[m] ? Math.min(22, h * .2) : Math.min(11, h * .14)) : MET[m] ? Math.min(h * .5, 30) : Math.min(h * .3, 13));
  const LN = (m, ax, ay, bx, by) => { const t = lw(m), L = Math.hypot(bx - ax, by - ay) / 2, ra = m === 'brd' ? t * 1.25 : t; return { parts: [SEG(ax, ay, bx, by, ra, ra, t)], ax: [(ax + bx) / 2, (ay + by) / 2, Math.atan2(by - ay, bx - ax), L], sz: [L, t, t, t] }; };
  const RNG = (m, cx, cy, hw, hh, rad) => { const th = m === 'brd' ? lw(m) * 1.25 : m === 'skt' ? 1.1 : 3.4; const W = m === 'brd' ? lw(m) : th * 1.4;
    return { parts: [RING(cx, cy, hw, hh, rad, th, W)], ax: [cx, cy, 0, 0], sz: [hw, hh, rad, m === 'brd' ? lw(m) : th] }; };
  // 발광 섬유의 틈은 글 아래쪽 오른편으로(글자를 가리지 않게)
  const FX = (m, w, h, o) => (m === 'fib' ? [w * .6, h * .8, -.05, w * .3] : o);
  const G = {
    btn: (m, w, h, s) => { const r = Math.min(Math.max(m === 'skt' ? 8 : 14, bev(m, h)), h / 2); return { parts: [BOX(w / 2, h / 2, w / 2, h / 2, r, bev(m, h), s.p * .5)], ax: FX(m, w, h, [w / 2, h / 2, -.1, w * .42]), sz: [w / 2, h / 2, r, 0] }; },
    pill: (m, w, h, s) => ({ parts: [BOX(w / 2, h / 2, w / 2, h / 2, h / 2, bev(m, h), s.p * .5)], ax: FX(m, w, h, [w / 2, h / 2, -.08, w * .4]), sz: [w / 2, h / 2, h / 2, 0] }),
    ibtn: (m, w, h, s) => { const r = Math.min(w, h) / 2; return { parts: [CIR(w / 2, h / 2, r * (1 - .05 * s.p), m === 'skt' ? 2.4 : r * .62)], ax: [w / 2, h / 2, 0, r * .8], sz: [r, r, r, 0] }; },
    tog: (m, w, h, s) => { const hh = h / 2 * .8, r = h * .4, x = h / 2 + (w - h) * s.y;
      return { parts: [BOX(w / 2, h / 2, w / 2, hh, hh, Math.min(h * .2, 6)), CIR(x, h / 2, r * (1 - .06 * s.p), r * .8, 1)], ax: [w / 2, h / 2, 0, w * .42], sz: [w / 2, hh, hh, 0] }; },
    chk: (m, w, h, s) => { const r = Math.min(6, w * .22); return { parts: [BOX(w / 2, h / 2, w / 2, h / 2, r, Math.min(w * .22, 5), s.p * .5)], ax: [w / 2, h / 2, 0, w * .4], sz: [w / 2, h / 2, r, 0] }; },
    rad: (m, w, h, s) => { const r = Math.min(w, h) / 2, rr = r - 1.8, P = [RING(w / 2, h / 2, rr, rr, rr, 1.6, 2.4)];
      if (s.y > .01) P.push(CIR(w / 2, h / 2, r * .5 * ease(s.y), r * .45, 1)); return { parts: P, ax: [w / 2, h / 2, 0, r], sz: [r * .5, r * .5, r * .5, 1.6] }; },
    tab: (m, w, h, s) => { const sw = w / 3, x = sw / 2 + sw * ease(s.y), y = h - 4, hw = sw / 2 - 8;
      if (m === 'brd') return LN(m, x - hw, y - 1, x + hw, y - 1);
      return { parts: [BOX(x, y, hw, 3, 3, 3)], ax: [x, y, 0, hw], sz: [hw, 3, 3, 0] }; },
    srch: (m, w, h, s) => ({ parts: [BOX(w / 2, h / 2, w / 2, h / 2, h / 2, bev(m, h, 1) * .8)], ax: [w / 2, h / 2, -.05, w * .42], sz: [w / 2, h / 2, h / 2, 0] }),
    card: (m, w, h, s) => { const r = Math.max(m === 'skt' ? 6 : 16, bev(m, h, 1)); return { parts: [BOX(w / 2, h / 2, w / 2, h / 2, r, bev(m, h, 1), s.p * .12)], ax: FX(m, w, h, [w / 2, h / 2, -.1, w * .4]), sz: [w / 2, h / 2, r, 0] }; },
    sheet: (m, w, h, s) => ({ parts: [BOX(w / 2, h / 2 + 24, w / 2, h / 2 + 24, 22, bev(m, h, 1))], ax: [w / 2, h / 2 + 24, 0, w * .4], sz: [w / 2, h / 2 + 24, 22, 0] }),
    dlg: (m, w, h, s) => ({ parts: [BOX(w / 2, h / 2, w / 2, h / 2, 20, bev(m, h, 1))], ax: [w / 2, h / 2, 0, w * .4], sz: [w / 2, h / 2, 20, 0] }),
    prog: (m, w, h, s, f) => { const P = [BOX(w / 2, h / 2, w / 2, h / 2, h / 2, m === 'fib' ? h * .5 : h * .22)];
      if (m !== 'fib') { const fw = Math.max(h, w * f); P.push(BOX(fw / 2, h / 2, fw / 2, h * .42, h * .42, h * .45, 0, 1)); }
      return { parts: P, ax: [w / 2, h / 2, 0, w / 2 - h / 2], sz: [w / 2, h / 2, h / 2, 0] }; },
    load: (m, w, h, s, f, t) => { const c = w / 2, R = w / 2 - 3, P = [];
      if (m === 'mov') { const a0 = t * .9; P.push(CIR(c, c, R * .62, R * .34)); for (let i = 0; i < 10; i++) { const a = a0 + i * Math.PI / 5; P.push(SEG(c + Math.cos(a) * R * .5, c + Math.sin(a) * R * .5, c + Math.cos(a) * R * .93, c + Math.sin(a) * R * .93, R * .13, R * .1, R * .2, 0, 1.2)); }
        P.push(CIR(c, c, R * .16, R * .12, 1)); return { parts: P, ax: [c, c, 0, R], sz: [R * .6, R * .6, R * .6, 0] }; }
      for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4 - Math.PI / 2, k = ((i - t * 8) % 8 + 8) % 8 / 8; P.push(CIR(c + Math.cos(a) * R * .74, c + Math.sin(a) * R * .74, R * (.09 + .16 * (1 - k)), R * .2)); }
      return { parts: P, ax: [c, c, 0, R], sz: [R, R, R, 0] }; },
    star: (m, w, h, s) => { const R = Math.min(w, h) / 2 - 1; return { parts: [STAR(w / 2, h / 2 + R * .06, R * (1 - .06 * s.p), 2.5, R * .06, R * .5)], ax: [w / 2, h / 2, 0, R], sz: [R * .78, R * .78, R * .78, 0] }; },
    clue: (m, w, h, s) => { const r = Math.min(w, h) / 2 - .5; return { parts: [CIR(w / 2, h / 2, r, r * .7)], ax: [w / 2, h / 2, 0, r], sz: [r, r, r, 0] }; },
    badge: (m, w, h, s) => ({ parts: [BOX(w / 2, h / 2, w / 2, h / 2, h / 2, h * .38)], ax: [w / 2, h / 2, 0, w * .35], sz: [w / 2, h / 2, h / 2, 0] }),
    div: (m, w, h) => LN(m, lw(m), h / 2, w - lw(m), h / 2),
    link: (m, w, h) => { const t = lw(m), g = m === 'brd' ? 1 : 6, o = LN(m, g, h / 2, w - g, h / 2);
      if (m !== 'brd') { o.parts.push(CIR(6, h / 2, 4.6, 3.4, 0, 1.5), CIR(w - 6, h / 2, 4.6, 3.4, 0, 1.5)); } return o; },
    lead: (m, w, h) => { const t = lw(m) * .8, y = 12, kx = w * .3; return { parts: [CIR(5, h - 6, 3.6, 2.8, 0, 1), SEG(5, h - 6, kx, y, t, t, t, 0, 1), SEG(kx, y, w - 2, y, t, t * .7, t, 0, 1)], ax: [kx, y, 0, w * .35], sz: [w * .35, t, t, t] }; },
    dial: (m, w, h, s, f, t) => { const c = w / 2, R = c - 1, a = -2.2 + 1.7 * ease(s.y);
      if (m === 'mov') {   // 무브먼트: 판 위에 얹은 톱니 바퀴 둘(큰 것 · 별 바퀴), 시곗바늘
        const P = [CIR(c, c, R, R * .1)], gear = (gx, gy, r, n, ph, tw) => { P.push(CIR(gx, gy, r * .78, r * .3, 1)); for (let i = 0; i < n; i++) { const q = ph + i * Math.PI * 2 / n; P.push(SEG(gx + Math.cos(q) * r * .7, gy + Math.sin(q) * r * .7, gx + Math.cos(q) * r, gy + Math.sin(q) * r, tw, tw * .7, r * .26, 1)); } P.push(CIR(gx, gy, r * .14, r * .1, 1)); };
        const sp = rmOn() ? 0 : t * .35; gear(c + R * .2, c + R * .16, R * .46, 14, sp, R * .045); gear(c - R * .4, c - R * .3, R * .26, 5, -sp * 1.8, R * .06);
        P.push(SEG(c, c, c + Math.cos(a) * R * .7, c + Math.sin(a) * R * .7, R * .04, R * .015, R * .3, 1));
        return { parts: P, ax: [c, c, 0, R], sz: [R, R, R, 0] }; }
      return { parts: [CIR(c, c, R, m === 'lns' ? R * .5 : R * .26), SEG(c, c, c + Math.cos(a) * R * .62, c + Math.sin(a) * R * .62, R * .05, R * .02, R * .06, 1, 0), CIR(c, c, R * .07, R * .06, 1)],
        ax: [c, c, 0, R], sz: [R, R, R, 0] }; },
    corner: (m, w, h) => { const t = m === 'skt' ? lw(m) * 1.05 : 2.9, o = 5; return { parts: [SEG(o, o, o, h - 5, t, t * .4, t, 0, 1.5), SEG(o, o, w - 5, o, t, t * .4, t, 0, 1.5), CIR(o + 1, o + 1, t * 2.3, t * 1.8, 0, 2),
      CIR(o + w * .26, o + w * .26, t * 1.3, t, 0, 0), SEG(o + 2, o + 2, o + w * .22, o + w * .22, t * .7, t * .5, t * .8, 0, 1.5)], ax: [w / 2, h / 2, 0, 0], sz: [w / 2, h / 2, 4, 0] }; },
    frame: (m, w, h) => RNG(m, w / 2, h / 2, w / 2 - 4, h / 2 - 4, m === 'skt' ? 2 : 8),
    ava: (m, w, h) => { const r = Math.min(w, h) / 2 - 4; return RNG(m, w / 2, h / 2, r, r, r); },
  };
  // ── 보기 ──
  const views = [], bad = {};
  const io = new IntersectionObserver((es) => es.forEach((e) => { const v = e.target.__mk; if (v) { v.vis = e.isIntersecting; if (v.vis) kick(); } }), { rootMargin: '200px' });
  const dpr = () => Math.min(window.devicePixelRatio || 1, 1.5);
  const cssv = (el, n) => getComputedStyle(el).getPropertyValue(n).trim();
  const hx = (h, d) => (/^#[0-9a-f]{6}$/i.test(h) ? h : d);
  const lumi = (h) => { const c = GLX.lin(h); return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; };
  const SK = { p: 0, y: 1, z: 2, w: 3 };
  const add = (box) => {
    if (box.__mk) return box.__mk;
    const cv = box.querySelector('canvas'); const st = [0, 0, 0, 0]; (box.dataset.st || '').split('').forEach((c) => { if (c in SK) st[SK[c]] = 1; });
    const v = { box, cv, m: box.dataset.m, c: box.dataset.c, vis: false, drawn: false, dirty: true, s: st.slice(), tg: st.slice(), fixed: !!box.dataset.fix, mo: null, hov: false, ms: 0, n: 0 };
    if (st[1]) box.classList.add('ck');
    box.__mk = v; cv.__mk = v; views.push(v); io.observe(cv); return v;
  };
  const drop = (root) => { for (let i = views.length - 1; i >= 0; i--) if (root.contains(views[i].box)) { io.unobserve(views[i].cv); views.splice(i, 1); } };
  const slow = () => 1;
  const play = (v) => { if (rmOn()) { v.dirty = true; kick(); return; } v.mo = { t0: performance.now() }; kick(); };
  const DUR = { sweep: 1300, press: 760, flash: 900, pulse: 1100, shift: 1500, leak: 1600, sel: 600 };
  const moOf = (v, now) => {
    const md = MA[v.m], kind = md.mo, mo = [-1, 0, 0, -1]; let extraP = 0, fill = v.c === 'prog' ? .62 : -1;
    if (v.c === 'prog') mo[0] = fill;
    if (v.mo) {
      const u = cl((now - v.mo.t0) / DUR[kind]), b = Math.sin(Math.PI * u);
      if (u >= 1) v.mo = null;
      if (kind === 'sweep') mo[3] = ease(u);
      else if (kind === 'press') { extraP = b * .95; mo[3] = ease(u); }
      else if (kind === 'flash') { mo[1] = Math.pow(b, 2); mo[3] = ease(u); }
      else if (kind === 'pulse' || kind === 'shift') mo[1] = b;
      else if (kind === 'leak') { mo[2] = b; }
      else if (kind === 'sel') mo[3] = -1;
      if (v.c === 'prog') mo[0] = .08 + .92 * ease(u);
      if (kind === 'leak' && v.c !== 'prog') mo[0] = -1;
    }
    if (v.m === 'fib' && v.c !== 'prog') mo[0] = -1;
    return { mo, extraP };
  };
  const theme = (el) => { const bg = hx(cssv(el, '--bg'), '#ffffff'); return { dark: lumi(bg) < .25, ink: hx(cssv(el, '--prim'), T.ink), shc: hx(cssv(el, '--shc'), T.ink) }; };
  const uni = (v, S, now, geo, mo, st, th, stage) => {
    const pk = new Float32Array(192), pp = new Float32Array(192), pq = new Float32Array(192), n = Math.min(geo.parts.length, 48);
    for (let i = 0; i < n; i++) { pk.set(geo.parts[i].r, i * 4); pp.set(geo.parts[i].k, i * 4); pq.set(geo.parts[i].q, i * 4); }
    const md = MA[v.m], t = (rmOn() ? 3 : now / 1000);
    return { uScale: S, uT: t, uMode: stage ? 1 : 0, uDark: th.dark ? 1 : 0, uIr: .5, uGold: 0, uFloor: 0, uK1: GLX.lin(T.glow), uK2: GLX.lin(T.markL), uInk: GLX.lin(th.ink), uBg: GLX.lin(T.night), uShc: GLX.lin(th.shc),
      uN: n, uR: pk, uP: pp, uQ: pq, uRip: new Float32Array(4), uDust: new Float32Array(4),
      uSt: new Float32Array(st), uMo: new Float32Array(mo), uAx: new Float32Array(geo.ax), uSz: new Float32Array(geo.sz),
      uEv: new Float32Array([stage ? stage.rot : 0, stage ? stage.studio : 0, stage ? 7 : 0, md.v]), uXf: new Float32Array(stage ? stage.xf : [0, 0, 1, 0]) };
  };
  const off = (geo, dx, dy) => { geo.parts.forEach((p) => { p.r[0] += dx; p.r[1] += dy; if (p.k[0] === 4) { p.r[2] += dx; p.r[3] += dy; } }); geo.ax[0] += dx; geo.ax[1] += dy; return geo; };
  // 거울 금속 위 글자: 앞 절 액체 은처럼 「금속 테 + 먹 면」(글자 대비)
  const FACE = { ag: 1, au: 1, mol: 1, oxi: 1, fib: 1 }, FC = { btn: 1, pill: 1, badge: 1 };
  const face = (m, c, geo) => { if (FACE[m] && FC[c]) geo.parts[0].q[2] = 1; return geo; };
  const kindOf = (m) => 'mk_' + MA[m].k;
  const usable = (m) => { const k = kindOf(m); if (bad[k]) return null; const r = GLX.ready(k); if (r === null) { bad[k] = 1; document.querySelectorAll(`.mke[data-m="${m}"]`).forEach((e) => e.classList.add('mkbad')); } return r; };
  const render = (v, now) => {
    const bw = v.box.clientWidth, bh = v.box.clientHeight; if (bw < 2) return true;
    if (!usable(v.m)) return bad[kindOf(v.m)] ? true : false;
    const S = dpr(), Wc = bw + PAD * 2, Hc = bh + PAD * 2, w = Math.round(Wc * S), h = Math.round(Hc * S);
    for (let i = 0; i < 4; i++) v.s[i] += (v.tg[i] - v.s[i]) * (rmOn() ? 1 : .28);
    const { mo, extraP } = moOf(v, now);
    const s = { p: Math.max(v.s[0], extraP), y: v.s[1], z: v.s[2], w: v.s[3] };
    const t = ((v.c === 'load' || (v.c === 'dial' && v.m === 'mov')) && v.hov && !rmOn()) ? now / 1000 : .35;
    const geo = face(v.m, v.c, off(G[v.c](v.m, bw, bh, s, mo[0] < 0 ? 1 : mo[0], t), PAD, PAD));
    const U = uni(v, S, now, geo, mo, [s.p, s.y, s.z, s.w], theme(v.box), null);
    const a0 = performance.now(), me = v.n < 8 || a0 < measUntil;
    const cv = GLX.draw(kindOf(v.m), w, h, U); if (!cv) return false; if (me) GLX.sync();
    const ms = performance.now() - a0;
    if (v.cv.width !== w || v.cv.height !== h) { v.cv.width = w; v.cv.height = h; }
    const ctx = v.ctx || (v.ctx = v.cv.getContext('2d')); ctx.clearRect(0, 0, w, h); ctx.drawImage(cv, 0, cv.height - h, w, h, 0, 0, w, h);
    v.n++; if (me && (v.n > 1 || !v.ms)) v.ms = v.ms && v.n > 1 ? v.ms * .7 + ms * .3 : ms;
    v.drawn = true; v.dirty = false; if (!v.on) { v.on = true; v.box.classList.add('on'); }
    return true;
  };
  const busy = (v) => !!v.mo || v.s.some((x, i) => Math.abs(x - v.tg[i]) > .003) || (v.hov && (v.c === 'load' || (v.c === 'dial' && v.m === 'mov')) && !rmOn());
  // ── 큰 무대 ──
  const SB = { el: document.getElementById('mkStage'), m: 'vel', c: 'btn', studio: 0, mo: null, vis: false, ms: 0, n: 0, s: [0, 0, 0, 0] };
  if (SB.el) { SB.cv = SB.el.querySelector('canvas'); SB.cv.__mk = SB; io.observe(SB.cv); }
  const stageGeo = (now) => { const r = SB.cv.getBoundingClientRect(); const cw = CO[SB.c].w, ch = CO[SB.c].h;
    const zs = Math.min(r.width * .7 / (cw + PAD * 2), r.height * .52 / (ch + PAD * 2), SB.c === 'clue' ? 7 : 4.5);
    return { r, cw, ch, zs, ox: r.width / 2 - (cw / 2 + PAD) * zs, oy: r.height * .5 - (ch / 2 + PAD) * zs }; };
  const renderStage = (now) => {
    if (!SB.el || !usable(SB.m)) return !!(SB.el && bad[kindOf(SB.m)]);
    const g = stageGeo(now), r = g.r; if (r.width < 2) return true;
    let S = Math.min(dpr(), Math.sqrt(4e5 / Math.max(1, r.width * r.height)));
    const w = Math.round(r.width * S), h = Math.round(r.height * S);
    const fake = { m: SB.m, c: SB.c, mo: SB.mo };
    if (!SB.mo && !rmOn() && now - (SB.last || 0) > 6000) { SB.mo = { t0: now }; SB.last = now; fake.mo = SB.mo; }
    const { mo, extraP } = moOf(fake, now); SB.mo = fake.mo;
    const s = { p: extraP, y: (SB.c === 'tog' || SB.c === 'chk' || SB.c === 'rad') ? 1 : SB.c === 'dial' || SB.c === 'tab' ? .5 + .5 * Math.sin(rmOn() ? 0 : now / 2400) : 0, z: 0, w: 0 };
    const t = rmOn() ? .35 : now / 1000;
    const geo = face(SB.m, SB.c, off(G[SB.c](SB.m, g.cw, g.ch, s, mo[0] < 0 ? 1 : mo[0], t), PAD, PAD));
    const U = uni(SB, S, now, geo, mo, [s.p, s.y, 0, 0], { dark: true, ink: T.ink, shc: T.ink }, { rot: rmOn() ? .15 : .55 * Math.sin(now / 5200), studio: SB.studio, xf: [g.ox, g.oy, g.zs, 0] });
    const a0 = performance.now(), me = SB.n < 30 || a0 < measUntil;
    const cv = GLX.draw(kindOf(SB.m), w, h, U); if (!cv) return false; if (me) GLX.sync();
    const ms = performance.now() - a0;
    if (SB.cv.width !== w || SB.cv.height !== h) { SB.cv.width = w; SB.cv.height = h; }
    const ctx = SB.ctx || (SB.ctx = SB.cv.getContext('2d')); ctx.drawImage(cv, 0, cv.height - h, w, h, 0, 0, w, h);
    SB.n++; if (me && SB.n > 4) SB.ms = SB.ms ? SB.ms * .85 + ms * .15 : ms;
    if (!SB.on) { SB.on = true; SB.el.classList.add('on'); notes(); }
    if (SB.n % 20 === 3) document.getElementById('mkStMs').textContent = `${w}×${h} · ${SB.ms.toFixed(1)} ms`;
    return true;
  };
  // 무대 주석: 손글씨 + 지시선(참고 G의 주석 배치)
  const NP = [[.22, .5, -1, 1], [.84, .26, 1, -1], [.6, .86, 1, 1]];
  const notes = () => {
    if (!SB.el) return; const g = stageGeo(0), r = g.r, md = MA[SB.m];
    const svg = document.getElementById('mkNotes'), nl = document.getElementById('mkNl'); let p = '', l = '';
    md.ft.forEach((t, i) => { const [fx, fy, sx, sy] = NP[i]; const ax = g.ox + (PAD + fx * g.cw) * g.zs, ay = g.oy + (PAD + fy * g.ch) * g.zs;
      const tw = Math.min(t.length * 10.5, r.width * .45), lx = sx < 0 ? cl(ax - Math.min(r.width * .14, 110), tw + 14, r.width) : cl(ax + Math.min(r.width * .14, 110), 0, r.width - tw - 14);
      const ly = cl(ay + sy * Math.min(r.height * .2, 90), 92, r.height - 64), ex = lx + (sx > 0 ? 1 : -1) * Math.min(tw, 60);
      p += `<circle cx="${ax}" cy="${ay}" r="3"/><path d="M${ax} ${ay}L${lx} ${ly}H${ex}"/>`;
      l += `<span style="left:${sx > 0 ? lx + 4 : ''}px;${sx < 0 ? 'right:' + (r.width - lx + 4) + 'px;' : ''}top:${ly - 26}px">${t}</span>`; });
    svg.setAttribute('viewBox', `0 0 ${r.width} ${r.height}`); svg.innerHTML = p; nl.innerHTML = l;
  };
  // ── 프레임 ──
  let raf = 0; const kick = () => { if (!raf) raf = requestAnimationFrame(frame); };
  const frame = (now) => {
    raf = 0; if (document.hidden) return; let more = false, budget = 14; const t0 = performance.now();
    for (const v of views) {
      if (!v.vis) continue;
      const act = busy(v);
      if (!act && v.drawn && !v.dirty) continue;
      if (!v.drawn && performance.now() - t0 > budget) { more = true; continue; }   // 처음 그리기는 프레임마다 나눠서
      if (render(v, now) === false) more = true; else if (act) more = true;
    }
    if (SB.vis) { if (!SB.dirty && SB.on && now - (SB.ld || 0) < 32) more = true; else { SB.ld = now; if (renderStage(now) === false || !rmOn() || SB.dirty) more = true; SB.dirty = false; } }   // 큰 무대는 30fps로 충분(천천히 도는 빛)
    if (more) kick();
  };
  const redraw = () => { views.forEach((v) => { v.dirty = true; }); SB.dirty = true; kick(); };
  document.getElementById('tgDark')?.addEventListener('click', () => setTimeout(redraw, 30));
  document.getElementById('tgRm')?.addEventListener('click', () => setTimeout(redraw, 30));
  matchMedia('(prefers-color-scheme: dark)').addEventListener?.('change', () => setTimeout(redraw, 30));
  document.addEventListener('visibilitychange', () => { if (!document.hidden) kick(); });
  window.addEventListener('resize', () => { clearTimeout(window.__mkR); window.__mkR = setTimeout(() => { redraw(); notes(); }, 120); });
  document.querySelectorAll('.mke').forEach(add);
  // ── 상호작용: 올리면 그 부품만 움직임, 누르면 눌림, 고르기, 포커스 ──
  const vOf = (e) => { const h = e.target.closest('.mkcell,.mkb,.mke'); if (!h) return null; const b = h.classList.contains('mke') ? h : h.querySelector('.mke'); return b && b.__mk; };
  let cur = null;
  document.addEventListener('pointerover', (e) => { const v = vOf(e); if (v === cur) return; if (cur) { cur.hov = false; cur.tg[0] = 0; kick(); } cur = v && !v.fixed ? v : null; if (cur) { cur.hov = true; play(cur); } });
  document.addEventListener('pointerdown', (e) => { const v = vOf(e); if (!v || v.fixed) return; v.tg[0] = 1; kick(); });
  document.addEventListener('pointerup', () => { views.forEach((v) => { if (!v.fixed && v.tg[0]) { v.tg[0] = 0; kick(); } }); });
  document.addEventListener('focusin', (e) => { const v = vOf(e); if (v && !v.fixed && e.target.matches(':focus-visible')) { v.tg[3] = 1; kick(); } });
  document.addEventListener('focusout', (e) => { const v = vOf(e); if (v && !v.fixed) { v.tg[3] = 0; kick(); } });
  // ── 자세히 ──
  const inf = document.getElementById('mkInf');
  const elH = (m, c, o = {}) => { const C = CO[c]; const w = o.w || C.w, h = o.h || C.h;
    return `<span class="mke${o.cls ? ' ' + o.cls : ''}" data-m="${m}" data-c="${c}" data-tx="${MA[m].tx}"${o.st ? ` data-st="${o.st}"` : ''}${o.fix ? ' data-fix="1"' : ''} style="width:${w}px;height:${h}px"><i class="mkf"></i><canvas aria-hidden="true"></canvas>${C.lab}</span>`; };
  const updMs = () => { const el = document.getElementById('mkMs'); if (!el || !inf) return; const a = [...inf.querySelectorAll('.mkb .mke')].map((e) => e.__mk?.ms || 0).filter(Boolean);
    el.textContent = (a.length ? `자세히 칸 ${(a.reduce((x, y) => x + y, 0) / a.length).toFixed(2)} ms` : '자세히 칸 —') + ` · 큰 무대 ${SB.ms ? SB.ms.toFixed(1) : '—'} ms (이 기기, GPU 동기화 포함)`; };
  const STN = [['', '기본'], ['p', '눌림'], ['y', '선택'], ['z', '비활성'], ['w', '포커스']];
  const select = (m, c, scroll) => {
    if (!inf) return; SB.m = m; SB.c = c; SB.n = 0; SB.ms = 0; SB.on = false; SB.el.classList.remove('on'); SB.studio = MA[m].bg === 'g' ? 1 : 0; SB.mo = null; SB.last = 0;
    const bb = SB.el.querySelector('[data-mk="bg"]'); bb.textContent = SB.studio ? '남보라 어둠으로' : '회색 스튜디오로'; bb.setAttribute('aria-pressed', 'false');
    SB.el.style.setProperty('--mkfb', `var(--fb-${m})`); SB.el.dataset.m = m;
    document.getElementById('mkStN').textContent = MA[m].n; document.getElementById('mkStC').textContent = CO[c].n + ' · ' + MA[m].ref;
    document.getElementById('mkStB').textContent = rmOn() ? '동작 줄이기 — 정지' : '천천히 도는 빛 · 6초마다 움직임';
    document.getElementById('mkNotes').innerHTML = ''; document.getElementById('mkNl').innerHTML = '';
    drop(inf); const md = MA[m], C = CO[c], dst = { tog: 'y', chk: 'y', rad: 'y' }[c] || '', kk = Math.min(1, 56 / C.w, 46 / C.h);
    const pair = ['lt', 'dk'].map((th) => `<div class="mkth ${th}"><small>${th === 'lt' ? '라이트' : '다크'}</small><button type="button" class="mkb" aria-label="${md.n} ${C.n} 눌러 보기">${elH(m, c, { st: dst })}</button>
      <div class="mkstates">${STN.map(([k, n]) => `<figure>${elH(m, c, { st: k, fix: 1, cls: 'sm', w: Math.round(C.w * kk), h: Math.round(C.h * kk) })}<figcaption>${n}</figcaption></figure>`).join('')}</div></div>`).join('');
    inf.innerHTML = `<h3 class="serif">${md.n} · ${C.n} <span class="rx">(규칙 예외)</span></h3>
      <div class="mkpair">${pair}</div>
      <dl class="mkdl"><dt>재질</dt><dd>${md.ft.join(' · ')}</dd><dt>쓰는 곳</dt><dd>${C.use} — 이 재질은 ${md.use}</dd>
      <dt>영감 · 출처</dt><dd>${md.ins}</dd><dt>한 프레임</dt><dd id="mkMs">재는 중…</dd>
      <dt>Compose · AGSL</dt><dd>${md.ag}. Compose에선 <code>Modifier.graphicsLayer { renderEffect = RenderEffect.createRuntimeShaderEffect(…) }</code> 또는 <code>ShaderBrush</code>로 부품 크기만큼</dd>
      <dt>낮은 API(32 이하)</dt><dd>${md.fb} — 이 페이지에서 셰이더 준비 전에 보이는 그림과 같음</dd></dl>`;
    inf.querySelectorAll('.mke').forEach(add);
    document.querySelectorAll('.mkcell').forEach((b) => b.setAttribute('aria-current', b.dataset.m === m && b.dataset.c === c ? 'true' : 'false'));
    setTimeout(updMs, 2500);
    if (scroll) document.getElementById('mkDetail').scrollIntoView({ behavior: rmOn() ? 'auto' : 'smooth', block: 'start' });
    kick();
  };
  document.addEventListener('click', (e) => {
    const cell = e.target.closest('.mkcell'); if (cell) { select(cell.dataset.m, cell.dataset.c, true); return; }
    const b = e.target.closest('.mkb'); if (b) { const v = b.querySelector('.mke').__mk; if (v) { if (['tog', 'chk', 'rad', 'tab', 'dial', 'star'].includes(v.c)) { v.tg[1] = v.tg[1] ? 0 : 1; v.box.classList.toggle('ck', !!v.tg[1]); } play(v); } return; }
    const k = e.target.closest('[data-mk]'); if (!k) return; const a = k.dataset.mk;
    if (a === 'bg') { SB.studio = SB.studio ? 0 : 1; k.textContent = SB.studio ? '남보라 어둠으로' : '회색 스튜디오로'; k.setAttribute('aria-pressed', String(!!SB.studio !== (MA[SB.m].bg === 'g'))); kick(); }
    if (a === 'play') { SB.mo = { t0: performance.now() }; SB.last = performance.now(); document.querySelectorAll('#mkInf .mkb .mke').forEach((x) => x.__mk && play(x.__mk)); kick(); }
    if (a === 'cost') { measUntil = performance.now() + 3000; views.forEach((v) => { v.ms = 0; }); SB.ms = 0; redraw(); setTimeout(() => costTable(), 3200); }
  });
  // ── 거르기 ──
  const F = { m: '', c: '', t: 'lt', empty: true };
  const CATS = { ctrl: 1, surf: 1, ind: 1, line: 1, orn: 1 };
  const applyF = () => {
    const g = document.querySelector('.mkgrid'); if (!g) return;
    g.closest('.mkgw').classList.toggle('dk', F.t === 'dk'); g.closest('.mkgw').classList.toggle('lt', F.t === 'lt'); g.classList.toggle('noempty', !F.empty);
    g.querySelectorAll('tbody tr').forEach((tr) => { tr.hidden = !!F.m && tr.dataset.m !== F.m; });
    g.querySelectorAll('[data-c]').forEach((td) => { if (td.tagName === 'BUTTON') return; const c = td.dataset.c; td.hidden = !!F.c && (CATS[F.c] ? CO[c].cat !== F.c : c !== F.c); });
    document.querySelectorAll('.mkch').forEach((b) => { const [k, v] = b.dataset.f.split(':'); b.setAttribute('aria-pressed', String(k === 'rm' ? document.body.classList.contains('rm') : k === 'empty' ? F.empty : F[k] === (v || ''))); });
    setTimeout(redraw, 30);
  };
  document.addEventListener('click', (e) => { const b = e.target.closest('.mkch'); if (!b) return; const [k, v] = b.dataset.f.split(':');
    if (k === 'rm') { document.getElementById('tgRm')?.click(); } else if (k === 'empty') F.empty = !F.empty; else F[k] = v || '';
    applyF(); });
  // ── 비용 ──
  const costTable = (force) => {
    const tb = document.querySelector('#mkCost tbody'); if (!tb) return;
    const by = {}; views.forEach((v) => { if (!v.ms) return; const k = v.box.closest('.mkcell') ? 'g' : v.box.closest('#mkInf') ? 'd' : null; if (!k) return; (by[v.m] = by[v.m] || { g: [], d: [] })[k].push(v.ms); });
    const av = (a) => (a && a.length ? (a.reduce((x, y) => x + y, 0) / a.length).toFixed(2) + ' ms' : '—');
    tb.innerHTML = ORD.map((m) => `<tr><td><b>${MA[m].n}</b></td><td>${GLX.stat[kindOf(m)] != null ? GLX.stat[kindOf(m)] + ' ms' : bad[kindOf(m)] ? '실패 → 정지 음영' : '—'}</td><td>${av(by[m]?.g)}</td><td>${av(by[m]?.d)}</td><td>${SB.m === m && SB.ms ? SB.ms.toFixed(1) + ' ms' : '—'}</td></tr>`).join('');
    if (force) redraw();
  };
  setInterval(() => { if (!document.hidden) { costTable(); updMs(); } }, 4000);
  select('vel', 'card', false);
  applyF();
  return { views, select, cost: costTable, stage: SB, bad, G };
})();
"""


def _fb_css():
    # 재질별 정지 음영(셰이더 준비 전 · 낮은 API 대체) — 토큰 밖 색이라 rx 블록 안
    fb = {
        "ag": "linear-gradient(180deg,#ffffff 0%,#d9dade 30%,#2a2a33 52%,#8e9097 70%,#c9cbd1 100%)",
        "au": "linear-gradient(180deg,#fff3c4 0%,#e3b65c 34%,#5a3d12 54%,#b98a3a 74%,#f2d08a 100%)",
        "gls": "radial-gradient(circle at 50% 55%,#d8e6ff 0%,#8fb0ff 35%,#2b3570 80%)",
        "vel": "radial-gradient(120% 140% at 50% 50%,#0b0720 55%,#3a2d7a 88%,#7d6fd0 100%)",
        "fib": "linear-gradient(180deg,#e6e7ea 0%,#9a9ca3 40%,#5a62ff 48%,#2f2a8a 52%,#9a9ca3 60%,#d3d4d8 100%)",
        "mol": "repeating-linear-gradient(160deg,#e9e9ee 0 7px,#8a8a96 9px,#c8c4dc 12px,#e9e9ee 15px)",
        "oxi": "radial-gradient(circle at 30% 40%,#3a3542 0 18%,transparent 30%),radial-gradient(circle at 75% 65%,#4a4552 0 14%,transparent 26%),linear-gradient(180deg,#d6d7db,#6c6e76)",
        "lns": "repeating-radial-gradient(circle at 50% 50%,#1a1660 0 5px,#2c2690 6px,#120f45 9px)",
        "prl": "radial-gradient(circle at 38% 32%,#ffffff 0%,#efe6ee 35%,#c9bfd0 100%)",
        "mar": "repeating-linear-gradient(125deg,#f4f4f7 0 14px,#b9b3c9 15px,#f4f4f7 17px,#e7e6ee 30px)",
        "pat": "linear-gradient(180deg,#5e5a7a 0%,#13101f 22%,#07060d 60%,#1c1830 100%)",
        "wng": "linear-gradient(135deg,#1d2fb0 0%,#5a2fc4 45%,#1fa2b8 100%)",
        "gem": "conic-gradient(from 20deg,#3b1f8a,#b8a0ff,#2a1666,#e0d6ff,#4b2aa0,#9f86ff,#3b1f8a)",
        "nac": "conic-gradient(from 90deg at 50% 60%,#f3eef4,#dfe8f5,#f2e5ef,#e6f1ea,#f3eef4)",
        "brd": "repeating-linear-gradient(60deg,#2a2fa8 0 3px,#5a62d8 4px,#1c1f6e 6px)",
        "mov": "repeating-linear-gradient(60deg,#f0cf7f 0 5px,#b98a3a 7px,#f0cf7f 10px)",
        "skt": "repeating-linear-gradient(0deg,transparent 0 11px,#a9a9b0 12px),repeating-linear-gradient(90deg,#c7c7cc 0 11px,#a9a9b0 12px)",
    }
    out = ":root{" + "".join(f"--fb-{k}:{v};" for k, v in fb.items()) + "}"
    out += "".join(f'.mke[data-m="{k}"] .mkf{{background:var(--fb-{k})}}' for k in fb)
    return out


CSS = r"""
/* ─── (규칙 예외) 재질 키트 ─── */
.mkfil{display:flex;flex-direction:column;gap:6px;margin:6px 0 12px}
.mkfr{display:flex;gap:8px;align-items:flex-start}.mkfr>span{flex:none;width:34px;font-size:12px;color:var(--ink2);padding-top:6px}
.mkfr>div{display:flex;gap:5px;overflow-x:auto;padding-bottom:2px;scrollbar-width:thin}
.mkch{flex:none;font:inherit;font-size:12.5px;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:999px;padding:5px 11px;cursor:pointer;min-height:32px}
.mkch[aria-pressed="true"]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.mkch:focus-visible,.mkcell:focus-visible,.mkb:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.mkgw{overflow:auto;max-height:min(78vh,900px);border:1px solid var(--line);border-radius:14px;background:var(--bg);color:var(--ink)}
.mkgrid{border-collapse:separate;border-spacing:0}
.mkgrid th,.mkgrid td{border-right:1px solid var(--line);border-bottom:1px solid var(--line);padding:0}
.mkgrid thead th{position:sticky;top:0;z-index:3;background:var(--bg);font-size:12px;padding:8px 6px;min-width:132px;text-align:left;vertical-align:bottom}
.mkgrid thead th b{display:block;font-weight:600}.mkgrid thead th small,.mkgrid .mkc0 small{display:block;color:var(--ink2);font-size:11px;font-weight:400}
.mkgrid .mkc0{position:sticky;left:0;z-index:2;background:var(--bg);min-width:118px;max-width:118px;text-align:left;padding:8px 10px;font-size:13px}
.mkgrid thead .mkc0{z-index:4}
.mkgrid td{width:132px;height:100px;text-align:center;vertical-align:middle}
.mkcell{all:unset;box-sizing:border-box;width:132px;height:100px;display:flex;align-items:center;justify-content:center;cursor:pointer;border-radius:4px}
.mkcell[aria-current="true"]{box-shadow:inset 0 0 0 2px var(--acc)}
.mkx span{display:block;font-size:11px;line-height:1.4;color:var(--ink2);padding:6px 8px;text-align:left}
.mkgrid.noempty .mkx span{visibility:hidden}
.mke{position:relative;display:inline-block;flex:none;vertical-align:middle;isolation:isolate}
.mke canvas{position:absolute;left:-10px;top:-10px;width:calc(100% + 20px);height:calc(100% + 20px);pointer-events:none;opacity:0;transition:opacity 150ms linear}
.mke.on canvas{opacity:1}.mke.on .mkf{opacity:0}
.mke .mkf{position:absolute;inset:0;border-radius:12px;transition:opacity 150ms linear;box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 2px 6px -2px rgba(0,0,0,.35)}
.nogl .mke .mkf,.mke.mkbad .mkf{opacity:1!important}.nogl .mke canvas,.mke.mkbad canvas{display:none}
.mke[data-c="pill"] .mkf,.mke[data-c="srch"] .mkf,.mke[data-c="badge"] .mkf,.mke[data-c="prog"] .mkf,.mke[data-c="ibtn"] .mkf,.mke[data-c="clue"] .mkf,.mke[data-c="load"] .mkf,.mke[data-c="dial"] .mkf{border-radius:999px}
.mke[data-c="tog"] .mkf{border-radius:999px;inset:10% 0}
.mke[data-c="chk"] .mkf{border-radius:6px}
.mke[data-c="rad"] .mkf,.mke[data-c="ava"] .mkf{border-radius:50%;background:none!important;border:3px solid;border-color:currentColor;opacity:.7}
.mke[data-c="frame"] .mkf{border-radius:8px;background:none!important;border:3px solid currentColor;opacity:.7}
.mke[data-c="tab"] .mkf{inset:auto 66% 1px 6px;height:6px;border-radius:3px}
.mke[data-c="div"] .mkf,.mke[data-c="link"] .mkf{inset:calc(50% - 2px) 0 auto;height:4px;border-radius:2px}
.mke[data-c="lead"] .mkf{inset:11px 0 auto 30%;height:2px;border-radius:1px}
.mke[data-c="corner"] .mkf{inset:2px;border-radius:2px;background:none!important;border:3px solid currentColor;border-right:0;border-bottom:0;opacity:.7}
.mke[data-c="star"] .mkf{clip-path:polygon(50% 2%,62% 36%,98% 38%,69% 60%,80% 95%,50% 74%,20% 95%,31% 60%,2% 38%,38% 36%);border-radius:0}
.mke[data-c="sheet"] .mkf{border-radius:20px 20px 0 0}
.mke .mkt{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:6px;font-size:14px;font-weight:600;letter-spacing:-.01em;pointer-events:none;z-index:1}
.mke .mkt svg{width:44%;height:44%;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.mke[data-tx="L"] .mkt{color:__HUD__;text-shadow:0 1px 2px rgba(0,0,0,.55)}
.mke[data-tx="D"] .mkt{color:__INK__;text-shadow:0 1px 1px rgba(255,255,255,.45)}
.mke[data-tx="T"] .mkt{color:__INK__;text-shadow:0 1px 1px rgba(255,255,255,.55)}
.mke:is([data-m="ag"],[data-m="au"],[data-m="mol"],[data-m="oxi"],[data-m="fib"]):is([data-c="btn"],[data-c="pill"],[data-c="badge"]) .mkt,.dk .mke[data-tx="T"] .mkt,body.alldark .ph .mke[data-tx="T"] .mkt{color:__HUD__;text-shadow:0 1px 2px rgba(0,0,0,.6)}
.mke[data-c="srch"] .mkt{justify-content:flex-start;padding-left:14px;font-weight:400;font-size:13.5px}.mke[data-c="srch"] .mkt svg{width:18px;height:18px}
.mke[data-c="card"] .mkt,.mke[data-c="dlg"] .mkt{flex-direction:column;align-items:flex-start;justify-content:flex-start;padding:16px 18px;gap:2px;text-align:left}
.mke[data-c="dlg"] .mkt{align-items:center;justify-content:center;text-align:center}
.mke .mkt small{font-size:12px;font-weight:400;opacity:.82}
.mke[data-c="sheet"] .mkt{flex-direction:column;justify-content:flex-start;padding-top:10px;gap:8px}.mkhd{display:block;width:34px;height:4px;border-radius:2px;background:currentColor;opacity:.45}
.mke[data-c="tab"] .mkt{align-items:flex-start;justify-content:space-around;font-size:12.5px;color:var(--ink)!important;text-shadow:none!important;font-weight:500}
.mke[data-c="badge"] .mkt{font-size:12px}
.mke[data-c="chk"] .mkt{opacity:0;transition:opacity 150ms}.mke[data-c="chk"].ck .mkt{opacity:1}.mke[data-st*="z"] .mkt{opacity:.4}
.mke[data-c="chk"] .mkt svg{width:72%;height:72%;stroke-width:2.8}
.mke[data-c="lead"] .mkt{inset:auto 0 auto 32%;top:-8px;height:18px;justify-content:flex-start;font:400 17px/1 'Nanum Pen Script',cursive;color:var(--ink)!important;text-shadow:none!important}
.mke[data-c="dial"] .mkt svg{width:100%;height:100%;stroke-width:1.6;opacity:.7}
.mkface{background:radial-gradient(circle at 50% 38%,var(--ink2) 0 18%,transparent 19%),radial-gradient(ellipse 34% 26% at 50% 86%,var(--ink2) 0 98%,transparent 100%);inset:7px!important;border-radius:50%;opacity:.55}
.mke.mini .mkt{font-size:11.5px}.mke.mini[data-c="card"] .mkt,.mke.mini[data-c="dlg"] .mkt{padding:8px 10px;font-size:11px}.mke.mini .mkt small{font-size:9.5px}
.mke.mini[data-c="tab"] .mkt{font-size:10.5px}.mke.mini[data-c="srch"] .mkt{font-size:11px;padding-left:9px}.mke.mini[data-c="srch"] .mkt svg{width:13px;height:13px}
.mke.mini[data-c="lead"] .mkt{font-size:14px}.mke.mini[data-c="sheet"] .mkt{padding-top:6px;gap:4px;font-size:11px}
.mke.sm .mkt{font-size:10px}.mke.sm:is([data-c="card"],[data-c="sheet"],[data-c="dlg"],[data-c="srch"],[data-c="lead"],[data-c="tab"],[data-c="btn"],[data-c="pill"]) .mkt{display:none}
/* 자세히 */
.mkd{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:20px;margin:18px 0 6px;scroll-margin-top:70px}
.mkst{position:relative;aspect-ratio:4/3;border-radius:18px;overflow:hidden;background:__NIGHT__;color:__HUD__;isolation:isolate}
.mkst canvas{position:absolute;inset:0;width:100%;height:100%;display:block;opacity:0;transition:opacity 150ms linear}.mkst.on canvas{opacity:1}
.mkstfb{position:absolute;left:30%;top:38%;width:40%;height:24%;border-radius:18px;background:var(--mkfb);opacity:.9}.mkst.on .mkstfb{display:none}
.mknotes{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}.mknotes path,.mknotes circle{fill:none;stroke:color-mix(in srgb,__HUD__ 70%,transparent);stroke-width:1}
.mknl span{position:absolute;max-width:45%;white-space:normal;font:400 19px/1.1 'Nanum Pen Script',cursive;color:__HUD__;text-shadow:0 1px 3px rgba(0,0,0,.6);pointer-events:none}
@media (max-width:520px){.mknl span{font-size:16px}}
.mkstb{position:absolute;right:14px;top:14px;display:flex;gap:6px}
.mkstb .play{background:color-mix(in srgb,__NIGHT__ 70%,transparent);color:__HUD__;border-color:color-mix(in srgb,__HUD__ 40%,transparent)}
.mkinf h3{font-size:19px;margin:2px 0 10px}
.mkpair{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.mkth{border-radius:14px;padding:10px;background:var(--bg);color:var(--ink);box-shadow:0 0 0 1px var(--line)}
.mkth>small{display:block;font-size:11.5px;color:var(--ink2);margin-bottom:6px}
.mkb{all:unset;box-sizing:border-box;display:flex;align-items:center;justify-content:center;min-height:120px;width:100%;cursor:pointer;border-radius:10px}
.mkstates{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:4px;margin-top:8px}
.mkstates figure{margin:0;display:flex;flex-direction:column;align-items:center;gap:6px;overflow:hidden;padding-top:10px}
.mkstates figcaption{font-size:10.5px;color:var(--ink2)}
.mkdl{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;font-size:12.5px;margin:12px 0 0}.mkdl dt{color:var(--ink2);white-space:nowrap}.mkdl dd{margin:0}
.mkdl code{font-size:11px;overflow-wrap:anywhere;word-break:break-all}
/* 조합 예 */
.mkcbs{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,640px),1fr));gap:22px}
.mkcb h4{font-size:17px;margin:0 0 2px}.mkcb>p{font-size:12.5px;color:var(--ink2);margin:0 0 8px}
.mkcbp{display:flex;gap:14px;flex-wrap:wrap}
.mkph{position:relative;height:100%;display:flex;flex-direction:column;gap:12px;padding:6px 20px 16px}
.mkbar{display:flex;align-items:center;justify-content:space-between;min-height:40px}.mkbar b{font-size:20px}
.mktabs{display:flex;justify-content:center}
.mkpanel,.mkinfo,.mkdlg{position:relative}
.mkpin{position:absolute;inset:0;padding:18px 18px;display:flex;flex-direction:column;gap:8px;z-index:2}
.mklib .mkpin{padding:26px 22px;gap:4px}
.mkrow{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:10px 0;border-bottom:1px solid color-mix(in srgb,__HUD__ 22%,transparent);color:__HUD__;text-shadow:0 1px 2px rgba(0,0,0,.55)}
.mkrow:last-child{border-bottom:0}.mkrow b{display:block;font-size:13.5px;font-weight:600}.mkrow small{font-size:11.5px;opacity:.8}
.mkacts{display:flex;gap:10px;align-items:center}
.mklib .mke[data-c="btn"] .mkt{font-size:0}.mklib .mke[data-c="btn"] .mkt::after{content:'새 사건';font-size:14px}
.mklib .mke[data-c="pill"] .mkt{font-size:0}.mklib .mke[data-c="pill"] .mkt::after{content:'가져오기';font-size:13.5px}
.mkskt{background:repeating-linear-gradient(0deg,transparent 0 13px,color-mix(in srgb,var(--ink) 7%,transparent) 14px),repeating-linear-gradient(90deg,transparent 0 13px,color-mix(in srgb,var(--ink) 7%,transparent) 14px);padding-left:30px}
.mkruler{position:absolute;left:6px;top:0;bottom:0;width:14px;background:repeating-linear-gradient(180deg,color-mix(in srgb,var(--ink) 55%,transparent) 0 1px,transparent 1px 7px),repeating-linear-gradient(180deg,color-mix(in srgb,var(--ink) 70%,transparent) 0 1px,transparent 1px 35px);background-size:6px 100%,12px 100%;background-repeat:repeat-y;border-right:1px solid color-mix(in srgb,var(--ink) 30%,transparent)}
.mkflw{position:absolute;right:10px;top:4px;width:54px;height:54px;transform:scaleX(-1)}.mkflw g{stroke:color-mix(in srgb,var(--ink) 55%,transparent)}
.mkhead b{font-size:21px;display:block}.mkhead small{font-size:12px;color:var(--ink2)}
.mkdots{display:block;height:1px;margin:6px 60px 4px 0;background:repeating-linear-gradient(90deg,var(--ink) 0 2px,transparent 2px 6px)}
.mkfig{position:relative;height:120px}
.mkhn{position:absolute;font:400 18px/1 'Nanum Pen Script',cursive;color:var(--ink);white-space:nowrap}
.mkl1{position:absolute;left:108px;top:22px;transform:scaleX(1)}.mkl2{position:absolute;left:108px;top:98px;transform:scaleY(-1)}
.mkl1 .mkt,.mkl2 .mkt{display:none}
.mkinfo dl{display:grid;grid-template-columns:auto 1fr;gap:5px 12px;font-size:12.5px;margin:0}.mkinfo dt{color:var(--ink2)}.mkinfo dd{margin:0}
.mkhn2{position:static;margin-top:8px;font-size:19px;color:var(--acc)}
.mktape{position:absolute;right:26px;top:300px;width:58px;height:18px;transform:rotate(14deg);background:color-mix(in srgb,var(--sc) 80%,transparent);box-shadow:0 1px 2px color-mix(in srgb,var(--shc) 30%,transparent);opacity:.85}
.mksm{font-size:12.5px;color:var(--ink2)}
.mkskt .mke[data-c="btn"] .mkt{font-size:0}.mkskt .mke[data-c="btn"] .mkt::after{content:'보드에 붙이기';font-size:14px}
.mkboard{position:relative;flex:1;border-radius:14px;background:color-mix(in srgb,var(--sc) 70%,transparent);box-shadow:inset 0 0 0 1px var(--line);overflow:hidden}
.mklk{position:absolute!important;transform-origin:0 50%}.mklk .mkf{opacity:.6}
.mknt{position:absolute;transform:rotate(-2deg)}.mknt:nth-child(odd){transform:rotate(2.5deg)}
.mknt .mke .mkt{display:none}.mkpin2{position:absolute;inset:0;display:flex;align-items:flex-end;padding:8px 10px;font-size:12px;z-index:2}
.mkpn{position:absolute!important;z-index:3}
.mkload{display:flex;flex-direction:column;gap:6px;padding-bottom:6px}.mkload small{font-size:12px;color:var(--ink2)}
.mkbg{display:flex;flex-direction:column;gap:12px;font-size:13px;line-height:1.6}.mkbg p{margin:0}
.mkdim{position:absolute;inset:0;background:color-mix(in srgb,var(--shc) 45%,transparent)}
.mkdlg{position:absolute;left:22px;right:22px;top:180px}
.mkdl .mkpin{padding:22px 20px;gap:8px;align-items:center;text-align:center;color:__INK__;text-shadow:0 1px 1px rgba(255,255,255,.5)}
.mkdl .mkpin b{font-size:17px}.mkdl .mkpin p{font-size:12.5px;margin:0;line-height:1.5}
.mkdl .mkacts{margin-top:4px}
.mkdl .mke[data-c="pill"] .mkt{font-size:0}.mkdl .mke[data-c="pill"] .mkt::after{content:'그만두기';font-size:13.5px}
.mkdl .mke[data-c="btn"] .mkt{font-size:0}.mkdl .mke[data-c="btn"] .mkt::after{content:'지우기';font-size:14px}
.mke.bare .mkt{display:none}
.mkco1{position:absolute!important;left:-6px;top:-6px;z-index:3}.mkco2{position:absolute!important;right:-6px;bottom:-6px;transform:rotate(180deg);z-index:3}
@media (max-width:900px){.mkd{grid-template-columns:1fr}}
@media (max-width:520px){.mkpair{grid-template-columns:1fr}.mkst{aspect-ratio:1}}
"""


def css(tok):
    return (RXB + CSS.replace("__HUD__", tok["hud"]).replace("__INK__", tok["ink"]).replace("__NIGHT__", tok["night"]) + _fb_css() + RXE)


def js(tok):
    ma, co = _js_data()
    return (RXB + JS.replace("__MA__", ma).replace("__CO__", co).replace("__TOK__", json.dumps(tok)).replace("__ORD__", json.dumps(ORDER)) + RXE)


def shader_src():
    return mkshader.src()


def shader_js():
    return mkshader.js_expr()
