/* 빛 한 장. 앱에서는 AGSL 셰이더 하나로 옮길 식이다. 화소마다 (자리, 시각) → (색, 짙기)만 셈하고 앞 장면은 기억하지 않는다.
   u: pal 색 묶음(0 책의 띠 · 1 자료의 일곱 색) · W H R 크기와 모서리 · tm 시각(초) · dk 어두운 화면 · lv 솟음 0–1 · k 키(1이면 그대로, 0이면 가라앉음) · bx bw ba 한 자리의 솟음(가로 0–1, 폭, 세기) · open 가운데에서 번진 만큼 0–1
      mv 바닥의 빛이 둘레로 옮겨 간 만큼 0–1 · loc 1이면 바닥은 그대로 두고 둘레로 이어짐(스크롤) · head tail 둘레를 탄 빛의 머리와 꼬리(아래 가운데 0 → 위 가운데 1) · a 전체 짙기 · top 위아래 뒤집기 */
const Lux = (() => {
 const U0 = { kind: 'flow', pal: 0, R: 28, tm: 3, dk: 0, lv: 0, k: 1, bx: .5, bw: .2, ba: 0, open: 1, mv: 0, loc: 0, head: -1, tail: -1, a: 1, top: false };
/*FIELD*/
 /* 낮은 해상도(q칸마다 한 화소)로 셈해 늘려 그린다. 빛이 닿지 않는 안쪽은 건너뛴다 */
 const raster = (o, q = 4) => { const u = { ...U0, ...o }, { W, H } = u, w = Math.ceil(W / q), h = Math.ceil(H / q), px = new Uint8ClampedArray(w * h * 4); u.reach = 0; u.side = 0; Field.frame(u); const out = [0, 0, 0, 0];
  for (let j = 0; j < h; j++) { const y0 = Math.min(H, (j + .5) * q), y = u.top ? H - y0 : y0, Y = H - y, wide = Y < u.reach || (u.side && y < u.side); if (!wide && !u.side) continue;
   for (let i = 0; i < w; i++) { const x = Math.min(W, (i + .5) * q); if (!wide && x > u.side && x < W - u.side) { i = Math.max(i, Math.floor((W - u.side) / q) - 1); continue; } Field.frag(x, y, u, out); const a = out[3] * u.a; if (a < .002) continue; const p = (j * w + i) * 4;
    /* 낮은 짙기에서 층이 보이지 않게 한 칸보다 작은 흩뿌림을 더한다 */
    const n = ((i * 7 + j * 13) % 16) / 16 - .47; px[p] = out[0] * 255 + n; px[p + 1] = out[1] * 255 + n; px[p + 2] = out[2] * 255 + n; px[p + 3] = a * 255 + n; } }
  return { w, h, px }; };
 const pad = []; /* 겹쳐 그릴 때 쓰는 작은 종이. 화면마다 하나씩 */
 const paint = (cv, os, q = 4) => { const c = cv.getContext('2d'), W = os.W, H = os.H, w = Math.ceil(W / q), h = Math.ceil(H / q); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; } c.clearRect(0, 0, w, h);
  for (const o of os.list) { if ((o.a ?? 1) < .01) continue; const r = raster({ ...os, ...o, list: 0 }, q), t = pad[0] || (pad[0] = document.createElement('canvas')); t.width = w; t.height = h; t.getContext('2d').putImageData(new ImageData(r.px, w, h), 0, 0); c.drawImage(t, 0, 0); } };
 return { raster, paint, U0 };
})();
