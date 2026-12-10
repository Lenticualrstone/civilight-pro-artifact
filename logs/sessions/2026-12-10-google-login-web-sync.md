# 2026-12-10 · Google 로그인 · 웹 버전 연동 조사

## 요청
- 사용자: 「이 앱에 Google 로그인 등을 사용하고, 이 앱을 기반으로 한 웹 버전(github.io)과 연동해서 사용해 볼 수는 없을까?」
- 세 가지 방법 설명 뒤 사용자: 「일단 기록. 2번이 가장 괜찮을 것 같은데. 3번은 이상적이긴 하지만 서버 유지비용 같은 게 발생할 수 있으니까.」

## 한 일
- 앱 확인: 인터넷 권한 없음(완전 오프라인), `core:model`은 순수 Kotlin, `core:format`은 `java.util.zip` · `File`에 묶임.
- 공식 문서(Credential Manager · AuthorizationClient, GIS 토큰 모델, Drive 권한 범위)와 참고 앱(draw.io, StackEdit)을 검색해 `research/google-login-web-sync.md`에 정리. 최소 구조 제안 포함.
- `notes/improvement-notes.md` 한 줄.

## 결정
- 범위 밖 · 기록만. 사용자 선호 = 2번(서버 없는 Google Drive 연동). 3번(Firebase)은 비용 걱정으로 뺌.

## 남은 일
- 범위를 바꿀지, `drive.file` vs `drive.appdata`, 웹은 뷰어만인지, 같은 Cloud 프로젝트 안 파일 공유 실험.
