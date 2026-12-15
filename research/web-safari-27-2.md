# Safari 27.2에서 웹 버전이 흰 화면이 되는 문제 (2026-12-15)

## 증상
- 아이패드 Safari에서 웹 버전(lenticualrstone.github.io/civilight-pro)이 흰 화면만 보임. 오류 문구 없음.
- 맥 WebKit(Safari 27.2와 같은 엔진)으로 재현: 첫 1초 화면은 맞다가 2~3초 뒤부터 카드가 원점에 쌓이고 글자가 한 글자씩 세로로 늘어서는 등 크기 계산이 무너짐.
- 크롬 · 엣지에서는 정상.

## 원인 확인
- WebKit wasm 최상위 최적화 컴파일러(OMG)를 끄면(`JSC_useOMGJIT=false`) 정상 → 엔진 JIT 문제.
- 공개 보고와 일치: Skiko의 `skiko.mjs`는 Skia 함수마다 `(...a) => (X = loadedWasm._["X"])(...a)` 꼴의 꼬리 호출 감싸개를 둔다. Safari 27.2 JIT가 이 호출을 최적화하면 0이나 1인 실수 인자가 NaN이 되어 Compose가 엉뚱한 크기로 그린다.
  - WebKit 버그 329421, JetBrains CMP-10986. 고침은 WebKit main(2026-11-03)에만 있고 27.2에는 없다(보고 기준).
- 어제(2026-12-14)의 「iPadOS 18.2 미만이라 WasmGC가 없다」 진단은 틀렸다. 사용자 화면이 어두운 안내가 아니라 흰 화면이었으므로 WasmGC 확인은 통과한 것이다. 그 안내 자체(18.2 미만용)는 그대로 둔다.

## 채용한 우회
- webpack 로더로 감싸개를 `{ try { return (...)(...a) } catch (e) { throw e } }`로 바꿔 꼬리 호출을 없앤다(971개). 동작은 같다.
- 압축(Terser) 뒤 결과물에 꼬리 호출 감싸개가 남으면 빌드를 멈추는 검사를 함께 둔다. Skiko가 꼴을 바꿔 로더가 하나도 못 찾을 때도 빌드를 멈춘다.
- 앱 저장소 웹 브랜치 `claude/qr-wireless-web` `ddab152`: `web/webpack/skiko-no-tail-call.cjs`, `web/webpack.config.d/skiko-no-tail-call.js`.
- 확인: 맥 WebKit(JIT 켠 채), 아이패드 가로 1180×820 · 세로 820×1180 크기로 1 · 3 · 8 · 14초 화면 모두 정상(QR까지). 실제 아이패드는 사용자 확인 필요. 휴대폰 연결 뒤 서재 화면은 WebKit에서 아직 못 봄.

## 출처 (모두 공개 GitHub, 코드는 그대로 가져오지 않고 같은 방식을 새로 씀)
- https://github.com/hhldiniz/Para-onde-foi-o-meu-dinheiro-/pull/31 — 같은 로더 방식, 원인 설명(329421 · CMP-10986)
- https://github.com/ber4444/compose-multiplatform-chess/pull/190 — 같은 방식, 맥 Safari 27.2에서 확인, 고침이 WebKit main에만 있다는 설명
- https://github.com/app-devper/pharmacy-app-kmp/pull/449 — 아이폰 Safari 27.2에서 JIT가 데워진 뒤 Compose 크기 계산이 깨지는 진단(우회는 없음)
- https://github.com/Codicem-I-S/safari-wasm-repro — 다른 증상(WebKit 334387, wasm→wasm import 호출). 이번 원인과 같은지는 확인 안 됨. 우회 뒤에도 문제가 남으면 다음 후보.

## 지울 때
- WebKit 고침이 든 Safari가 퍼지면 두 파일을 지운다. 지운 뒤 맥 WebKit으로 14초 이상 화면을 다시 확인.
