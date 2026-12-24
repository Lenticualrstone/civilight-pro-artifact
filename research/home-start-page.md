# 메인 홈과 펼친 화면의 구역 (2026-12-24)

시안 「4 홈」의 메인 홈과 「15 배경 빛」의 검색 · 펼친 화면의 근거. 생각만 가져오고 그림과 코드는 새로 그렸다.

## 브라우저 첫 화면 · 검색
| 참고안 | 본 것 | 가져온 것 |
| --- | --- | --- |
| [Chrome 새 탭 도움말](https://support.google.com/chrome/answer/11032183?hl=en) | 검색창 → 바로가기 → 카드 순서, 이어 보던 것을 카드로, 바로가기와 카드는 끌 수 있음 | 이름 → 검색 → 새로 만들기 → 이어 쓰기 → 최근 프로젝트의 순서 |
| [Material Search](https://github.com/material-components/material-components-android/blob/master/docs/components/Search.md) (Apache-2.0) | 검색 바가 그대로 커져 검색 화면이 됨, 옆의 아이콘은 비켜남 | 입력란이 제자리에서 위로 올라감, 돋보기가 뒤로 화살표로 |
| [Compose 검색 바](https://developer.android.com/develop/ui/compose/components/search-bar) | 검색이 앱의 주된 기능일 때 늘 보이는 입력란, 펼치면 제안과 결과 | 입력 전에는 최근 검색 · 최근 페이지, 입력하면 종류별 결과 |
| [Safari 시작 페이지](https://support.apple.com/guide/iphone/customize-your-safari-settings-iphb3100d149/ios) (요약으로만 읽음) | 즐겨찾기 · 제안 · 최근 닫은 탭 · 배경 이미지 | 새로 가져온 것 없음 |
| [Dropbox의 홈](https://medium.com/dropbox-design/34a9f338668c) (검색으로만 봄) | 첫 화면을 최근 파일로 | 최근 프로젝트 넷(펼친 화면 셋), 나머지는 「모두 보기」 |

정한 것
- 첫 화면은 스크롤 없이 한 장. 맨 아래는 비워 빛의 자리로 둔다.
- 목록은 「모든 프로젝트」 쪽으로 옮긴다. 최근 페이지는 입력란을 누르면 나온다.
- 새로 만들기는 이미 있는 기능 넷(프로젝트 · 페이지 · 메모 · 가져오기)만. 새 기능은 없다. 바뀌는 것은 검색의 범위(한 프로젝트 → 모든 프로젝트).

## 펼친 화면의 구역
- [표준 레이아웃](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts): 목록과 본문은 나란한 두 칸.
- [화면의 구성](https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-basics): 이동 자리와 본문 자리를 나누고, 묶을 때는 면을 쓴다.
- 정한 것: 바닥은 옅은 회색 한 장, 사이드바의 글은 바닥 위, 본문만 흰 종이(바깥 여백 8 · 모서리 20 · 1px 테두리). 빛은 종이의 둘레만 탄다.

읽지 못함: M3의 「Parts of layout」(404), Chrome 안드로이드 새 탭 소개 글(404), Notion 새 홈 탭의 자세한 구성.
