// 그려진 화면에서 여백을 잰다. CSS 값이 아니라 실제로 보이는 글자 · 아이콘의 끝을 기준으로 한다.
// 면이 없는 버튼도 잰다: 누름 · 포커스 때 면이 나타나면 어긋남이 그대로 보이기 때문이다.
window.uiCheck = function (root, name) {
  const out = [], S = getComputedStyle, px = v => parseFloat(v) || 0;
  const say = (kind, e, msg) => out.push([name, kind, (e.getAttribute('aria-label') || e.textContent || e.placeholder || e.tagName).trim().slice(0, 18), msg].join(' | '));
  const hid = e => S(e).visibility === 'hidden';
  const seen = e => { const b = e.getBoundingClientRect(); return b.width > 2 && b.height > 2; };
  const surf = s => (s.backgroundColor !== 'rgba(0, 0, 0, 0)' && s.backgroundColor !== 'transparent') || px(s.borderLeftWidth) > 0 || /inset/.test(s.boxShadow);
  // 안에 보이는 것들의 네모: 글자는 줄 상자, 아이콘은 실제 획, 면이 있는 자식은 면
  function ink(e) {
    const r = [];
    (function walk(n) {
      if (n.nodeType === 3) { if (n.data.trim()) { const g = document.createRange(); g.selectNodeContents(n); const c = S(n.parentElement).textOverflow === 'ellipsis' ? n.parentElement.getBoundingClientRect() : { left: -1e9, right: 1e9 }; for (const b of g.getClientRects()) if (b.left < c.right) r.push({ l: Math.max(b.left, c.left), r: Math.min(b.right, c.right), t: b.top, b: b.bottom, k: 'text', n }); } return; }   // 말줄임은 보이는 만큼만
      if (n.nodeType !== 1) return;
      if (n !== e && (hid(n) || S(n).opacity === '0')) return;
      const b = n.getBoundingClientRect(); if (b.width < 2) return;
      if (n.tagName.toLowerCase() === 'svg') {
        let L = 1e9, R = -1e9, T = 1e9, B = -1e9; const k = b.width / n.viewBox.baseVal.width, h = S(n).stroke === 'none' ? 0 : px(S(n).strokeWidth) / 2, vb = n.viewBox.baseVal;
        n.querySelectorAll('path,circle,rect,line,polyline').forEach(p => { const q = p.getBBox(); L = Math.min(L, q.x - vb.x - h); R = Math.max(R, q.x - vb.x + q.width + h); T = Math.min(T, q.y - vb.y - h); B = Math.max(B, q.y - vb.y + q.height + h); });
        r.push({ l: b.left + L * k, r: b.left + R * k, t: b.top + T * k, b: b.top + B * k, k: 'icon', n, box: b }); return;
      }
      if (n !== e && surf(S(n))) { r.push({ l: b.left, r: b.right, t: b.top, b: b.bottom, k: 'box', n }); return; }
      n.childNodes.forEach(walk);
    })(e);
    return r;
  }
  const R = root.getBoundingClientRect();
  root.querySelectorAll('button, a, [data-control]').forEach(e => {
    const s = S(e); if (!seen(e) || hid(e) || s.display === 'inline') return;
    const b = e.getBoundingClientRect(), q = ink(e); if (!q.length) return;
    // 아이콘 상자(20)의 속 빈 칸은 4까지 봐준다: 상자 기준으로도 재서 둘 중 고른 쪽을 쓴다
    const L = q.reduce((m, x) => x.l < m.l ? x : m), Z = q.reduce((m, x) => x.r > m.r ? x : m);
    const l = L.l - b.left, r = b.right - Z.r, lb = L.box ? L.box.left - b.left : l, rb = Z.box ? b.right - Z.box.right : r;
    const T = Math.min(...q.map(x => x.t)) - b.top, B = b.bottom - Math.max(...q.map(x => x.b));
    const iconOnly = q.every(x => x.k !== 'text');          // 아이콘 · 얼굴만 있는 버튼
    // 줄(목록 · 메뉴)은 칸의 폭을 다 채우고 왼쪽부터 놓인다: 오른쪽이 비는 것은 맞고, 대신 양쪽 여백의 바닥만 본다
    const ps = S(e.parentElement), pb = e.parentElement.getBoundingClientRect(), inW = pb.width - px(ps.paddingLeft) - px(ps.paddingRight) - px(ps.borderLeftWidth) * 2;
    const centered = s.justifyContent === 'center' || (s.textAlign === 'center' && s.display !== 'flex') || (s.display === 'flex' && s.flexDirection === 'column' && s.alignItems === 'center');
    const grow = !centered && (ps.flexDirection === 'column' || ps.display === 'block') && b.width >= inW - 1;
    const pill = px(s.borderTopLeftRadius) >= b.height / 2 - 1, tol = 4.5;   // 부품은 3 안쪽을 겨누고, 글꼴 차이로 1.5를 더 봐준다
    if (Math.min(l, r, lb, rb) < -1) say('넘침', e, `왼 ${l.toFixed(1)} 오 ${r.toFixed(1)}`);
    else if (!grow && Math.abs(l - r) > tol) say('좌우 다름', e, `왼 ${l.toFixed(1)} 오 ${r.toFixed(1)}`);
    if (!iconOnly) {
      const min = pill ? 12 : 8;                              // 끝이 둥글면 글자가 곡선에 닿지 않게 더 띄운다
      const rr = grow ? px(s.paddingRight) : rb; if (Math.min(lb, rr) < min - .5) say('안쪽 좁음', e, `왼 ${lb.toFixed(1)} 오 ${rr.toFixed(1)} (${min} 이상)`);
    }
    if (iconOnly || pill) { if (Math.abs(T - B) > 5) say('위아래 다름', e, `위 ${T.toFixed(1)} 아래 ${B.toFixed(1)}`); }
    if (b.height < 47.5 || b.width < 43.5) say('작은 자리', e, `${b.width.toFixed(0)}×${b.height.toFixed(0)}`);
    if (e.scrollWidth > e.clientWidth + 1 && s.overflow === 'visible' && !grow) say('글 넘침', e, `${e.scrollWidth}>${e.clientWidth}`);
  });
  // 입력란
  root.querySelectorAll('input').forEach(e => { const s = S(e), p = S(e.parentElement); const l = px(s.paddingLeft) + (surf(s) ? 0 : px(p.paddingLeft)); if (seen(e) && !hid(e) && !e.previousElementSibling?.matches('button') && l < 12) say('안쪽 좁음', e, `왼 ${l}`); });
  // 위아래 균형: 막대(header · footer)는 안에 보이는 것으로, 사이드바와 면이 있는 상자는 안쪽 여백으로 견준다
  root.querySelectorAll('header, footer').forEach(e => {
    if (!seen(e) || hid(e)) return; const q = ink(e); if (!q.length) return; const b = e.getBoundingClientRect();
    const t = Math.min(...q.map(x => x.t)) - b.top, u = b.bottom - Math.max(...q.map(x => x.b)); if (Math.abs(t - u) > 6) say('막대 위아래 다름', e, `위 ${t.toFixed(1)} 아래 ${u.toFixed(1)}`);
  });
  root.querySelectorAll('nav, aside, section, div').forEach(e => {
    const s = S(e), first = e.firstElementChild; if (!seen(e) || hid(e) || !first || !(e.tagName === 'NAV' || (surf(s) && px(s.borderTopLeftRadius) >= 8))) return;
    if (first.getBoundingClientRect().height <= 4) return;          // 시트의 손잡이
    if (Math.abs(px(s.paddingTop) - px(s.paddingBottom)) > 4) say('상자 위아래 다름', e, `위 ${s.paddingTop} 아래 ${s.paddingBottom}`);
  });
  // 면이 있는 상자: 안에 보이는 것의 왼쪽 끝과 오른쪽 끝을 견준다(양 끝이 다 찬 가로 상자만)
  root.querySelectorAll('div, section, nav, aside, span').forEach(e => {
    const s = S(e); if (!seen(e) || hid(e) || !surf(s) || px(s.borderTopLeftRadius) < 8 || e.closest('button, a') || s.display !== 'flex' || s.flexDirection !== 'row' || e.children.length < 2) return;
    const q = ink(e); if (!q.length) return; const b = e.getBoundingClientRect(), l = Math.min(...q.map(x => x.l)) - b.left, r = b.right - Math.max(...q.map(x => x.r));
    const last = e.lastElementChild.getBoundingClientRect(); if (b.right - px(s.paddingRight) - last.right > 1) return;
    if (px(S(e.lastElementChild).flexGrow) > 0 && r > l) return;   // 글이 짧아 오른쪽이 빈 것
    if (Math.abs(l - r) > 4.5) say('상자 좌우 다름', e, `왼 ${l.toFixed(1)} 오 ${r.toFixed(1)}`);
  });
  // 화면 밖 · 잘림. 넘겨 보는 칸은 data-scroll="up"(위로 이어짐) · "down"(아래로 이어짐)으로 밝힌다: 그 방향의 세로 넘침만 눈감고 나머지는 그대로 잰다
  const goes = (e, d) => { const c = e.closest('[data-scroll]'); return !!c && root.contains(c) && c.dataset.scroll === d; };
  const flip = e => window.uiBig && e.closest('[role=menu]');   // 붙은 메뉴는 앱에서 위아래로 뒤집힌다. 멈춘 그림은 못 뒤집으므로 큰 글자에서만 넘어간다
  // 큰 글자 시험에서는 본문 칸이 길어져 넘겨 보게 되는 것은 어긋남이 아니다. 시트 · 메뉴 · 대화상자 · 막대가 화면을 벗어나면 누를 수 없으므로 그대로 잡는다
  const flow = e => { if (!window.uiBig) return false; let n = e; for (; n && n !== root && !(n.parentElement.tagName === 'MAIN' && n.tagName === 'DIV'); n = n.parentElement) if (S(n).position === 'absolute' && n.tagName !== 'LABEL') return false; return !!n && n !== root && S(n).position !== 'absolute'; };
  root.querySelectorAll('*').forEach(e => {
    if (e.closest('svg') && e.tagName !== 'svg') return; const b = e.getBoundingClientRect(); if (b.width < 3 || hid(e) || e.closest('[data-free]')) return;
    if (b.right > R.right + 1 || (b.bottom > R.bottom + 1 && !goes(e, 'down') && !flow(e) && !flip(e)) || (b.top < R.top - 1 && !goes(e, 'up') && !flow(e)) || b.left < R.left - 1) say('화면 밖', e, `${Math.round(b.left - R.left)} ~ ${Math.round(b.right - R.left)}, 위 ${Math.round(b.top - R.top)}, 아래 ${Math.round(b.bottom - R.bottom)}`);
    if (!e.children.length && !(window.uiBig && e.tagName === 'INPUT') && e.scrollWidth > e.clientWidth + 1 && S(e).display !== 'inline' && S(e).textOverflow !== 'ellipsis' && e.tagName !== 'svg') say('글 잘림', e, '');
  });
  root.querySelectorAll('main > div').forEach(e => { if (!e.dataset.scroll && !e.matches('[data-free]') && !flow(e) && e.scrollHeight > e.clientHeight + 1) say('세로 넘침', e, `${e.scrollHeight - e.clientHeight}`); });
  // 여백 먹힘: 내용이 상자보다 길어 아래(위) 여백을 파고든 곳. 상자 밖으로 나가지 않아 위의 규칙이 못 잡는다
  root.querySelectorAll('div, section, main, nav, aside, footer').forEach(e => {
    const s = S(e), pb = px(s.paddingBottom), pt = px(s.paddingTop); if (!seen(e) || hid(e) || e.closest('[data-free]') || Math.max(pb, pt) < 8 || flow(e)) return; const b = e.getBoundingClientRect();
    [...e.children].forEach(c => { const k = S(c); if (!seen(c) || hid(c) || k.position === 'absolute') return; const r = c.getBoundingClientRect(), d = r.bottom + Math.min(0, px(k.marginBottom)) - (b.bottom - pb), u = b.top + pt - r.top + Math.min(0, px(k.marginTop));
      if (pb >= 8 && d > 2 && e.dataset.scroll !== 'down') say('여백 먹힘', c, `아래 ${d.toFixed(0)}`); if (pt >= 8 && u > 2 && e.dataset.scroll !== 'up') say('여백 먹힘', c, `위 ${u.toFixed(0)}`); });
  });
  const vis = e => seen(e) && !hid(e) && S(e).opacity !== '0' && !(function up(n) { return n && n !== root && (S(n).opacity === '0' || up(n.parentElement)); })(e.parentElement);
  // 빛 같은 장식 층은 누르는 것 뒤에 놓인다. 잠깐 지나가는 물결은 data-free="pass", 가는 테두리는 "rim"으로 밝힌다
  const depth = e => { const s = S(e); return s.position === 'static' && s.opacity === '1' && s.transform === 'none' ? -1 : (parseInt(s.zIndex) || 0); };
  const above = (a, b) => { let p = a; while (!p.contains(b)) p = p.parentElement; const up = e => { while (e.parentElement !== p) e = e.parentElement; return e; }, x = up(a), y = up(b), d = depth(x) - depth(y); return d ? d > 0 : !!(y.compareDocumentPosition(x) & 4); };
  root.querySelectorAll('[data-free=""]').forEach(l => { if (!(+S(l).opacity) || S(l).visibility === 'hidden' || S(l).pointerEvents !== 'none') return; const a = l.getBoundingClientRect(), w = l.closest('[role="dialog"], [role="status"]'); root.querySelectorAll('button, a, input, textarea').forEach(e => { const b = e.getBoundingClientRect(); if ((!w || w.contains(e)) && vis(e) && a.left < b.right && b.left < a.right && a.top < b.bottom && b.top < a.bottom && above(l, e)) say('장식이 덮음', e, ''); }); });
  // 메뉴는 누른 것을 덮지 않는다. 누른 것에는 data-anchor를 단다
  root.querySelectorAll('[role=menu], [data-menu]').forEach(m => { if (!vis(m) || m.closest('[data-free]')) return; const a = [...root.querySelectorAll('[data-anchor]')].filter(vis), x = m.getBoundingClientRect(); if (!a.length) return say('메뉴 자리 없음', m, 'data-anchor가 없음');
    a.forEach(e => { const y = e.getBoundingClientRect(), h = Math.min(x.bottom, y.bottom) - Math.max(x.top, y.top); if (h > 1 && Math.min(x.right, y.right) - Math.max(x.left, y.left) > 1) say('메뉴가 덮음', e, `${Math.round(h)}`); }); });
  // 한 줄을 똑같이 나눈 버튼은 폭도 같아야 한다
  root.querySelectorAll('button, a').forEach(e => { const q = e.nextElementSibling; if (!q || !q.matches('button, a') || !vis(e) || !vis(q) || S(e.parentElement).flexDirection !== 'row') return; const g = +S(e).flexGrow; if (!g || g !== +S(q).flexGrow || S(e).flexBasis !== S(q).flexBasis) return; const d = Math.abs(e.getBoundingClientRect().width - q.getBoundingClientRect().width); if (d > 1) say('폭 다름', e, `옆 버튼과 ${d.toFixed(1)}`); });
  // 보낼 글이 없으면 보내기는 꺼져 있어야 한다
  root.querySelectorAll('[aria-label="보내기"], [aria-label="메모 저장"]').forEach(e => { const i = [...root.querySelectorAll('input, textarea')].filter(vis).pop(); if (!vis(e) || !i || i.value) return; const L = c => (c.match(/[\d.]+/g) || []).slice(0, 3).reduce((a, v) => a + +v, 0) / 3, k = Math.abs(L(S(e).backgroundColor) - L(S(root).color)); if (k < 60) say('보내기 상태', e, '빈 입력인데 켜짐'); });
  // 고른 얼굴과 입력란의 화자는 같아야 한다
  root.querySelectorAll('[aria-label^="지금 화자 "]').forEach(e => { const n = e.getAttribute('aria-label').slice(6), i = [...root.querySelectorAll('input[placeholder$="의 대사"]')].filter(vis)[0]; if (vis(e) && i && i.placeholder !== n + '의 대사') say('화자 다름', e, i.placeholder); });
  const layer = e => { for (let n = e; n && n !== root; n = n.parentElement) if (S(n).position === 'absolute' || S(n).position === 'fixed') return n; return root; };
  // 한 줄 안의 가운데: 가운데 맞춤인 가로 줄에서 글 · 아이콘 · 얼굴의 중심이 줄의 중심과 같은가
  root.querySelectorAll('*').forEach(e => {
    const s = S(e); if (s.display !== 'flex' || s.flexDirection !== 'row' || s.alignItems !== 'center' || !vis(e) || e.children.length < 2) return;
    const b = e.getBoundingClientRect(), mid = (b.top + px(s.paddingTop) + b.bottom - px(s.paddingBottom)) / 2;
    [...e.children].forEach(c => { if (!vis(c) || S(c).position === 'absolute') return; const q = ink(c); if (!q.length) return; const m = (Math.min(...q.map(x => x.t)) + Math.max(...q.map(x => x.b))) / 2; if (Math.abs(m - mid) > 3) say('가운데 어긋남', c, `${(m - mid).toFixed(1)}`); });
  });
  // 끝선: 같은 층에 있는 묶음들의 왼쪽 · 오른쪽 끝이 1–7만큼만 어긋난 곳(맞추려다 만 자리)
  const edges = new Map();
  root.querySelectorAll('p, h1, h2, button, a, input, svg, span').forEach(e => {
    if (!vis(e) || e.closest('[data-free]')) return; const s = S(e), up = e.parentElement.closest('button, a, p, h1, h2'); if (up || s.display === 'inline' && e.tagName !== 'A') return;
    if (e.tagName === 'SPAN' && !surf(s) && ![...e.childNodes].some(n => n.nodeType === 3 && n.data.trim())) return;
    const b = e.getBoundingClientRect(), L = layer(e), k = edges.get(L) || edges.set(L, []).get(L); let l = b.left, r = b.right;
    if ((e.tagName === 'BUTTON' || e.tagName === 'A') && !surf(s)) { const q = ink(e); if (!q.length) return; const own = q.length === 1; l = Math.min(...q.map(x => x.box && !own ? x.box.left : x.l)); r = Math.max(...q.map(x => x.box && !own ? x.box.right : x.r)); /* 아이콘 하나뿐이면 보이는 획으로 */ }
    k.push({ e, l, r, full: b.width });
  });
  if (R.width < 1200) edges.forEach(k => {   // 규격 보드의 표는 빼고 화면만
    const count = new Map(); k.forEach(x => count.set(Math.round(x.l), (count.get(Math.round(x.l)) || 0) + 1));
    k.forEach(x => { const l = Math.round(x.l); if (count.get(l) > 1) return; const near = [...count].find(([v, n]) => n >= 3 && Math.abs(v - l) >= 1.5 && Math.abs(v - l) <= 7); if (near) say('왼쪽 끝선', x.e, `${l - Math.round(R.left)} · 다른 것들은 ${near[0] - Math.round(R.left)}`); }); });
  // 같은 부품은 같은 높이
  root.querySelectorAll('button').forEach(e => { const h = Math.round(e.getBoundingClientRect().height); if (vis(e) && h % 8 && !e.querySelector('p') && !e.closest('[data-big]')) say('높이 단계 밖', e, h); });
  // 둥근 면 잘림: 둥글기가 있는 면이 넘침을 숨기는 부모에게 좌우로 잘려 각져 보이는 곳
  root.querySelectorAll('*').forEach(e => { const s = S(e); if (!vis(e) || !surf(s) || px(s.borderTopLeftRadius) < 8 || e.closest('[data-free]')) return; const b = e.getBoundingClientRect(); if (b.width < 40) return;
    for (let n = e.parentElement; n && n !== root; n = n.parentElement) { if (S(n).overflowX === 'visible' || S(n).overflowX === 'auto' || S(n).overflowX === 'scroll') continue; const c = n.getBoundingClientRect(); if (c.width < 2 || c.height < 2) return; if (b.left < c.left - 1 || b.right > c.right + 1) { say('둥근 면 잘림', e, `왼 ${(c.left - b.left).toFixed(0)} 오 ${(b.right - c.right).toFixed(0)}`); return; } } });
  // 나란한 버튼의 높이
  root.querySelectorAll('*').forEach(e => { const s = S(e); if (s.display !== 'flex' || s.flexDirection !== 'row') return; const h = [...e.children].filter(c => c.tagName === 'BUTTON' && vis(c)).map(c => Math.round(c.getBoundingClientRect().height)); if (new Set(h).size > 1) say('나란한 높이 다름', e, h.join(' ')); });
  // 글자끼리 겹침 · 한두 글자만 남은 마지막 줄
  // 스크롤로 가려진 것은 세지 않는다: 넘침을 숨기는 조상 안에 보이는 만큼만
  const shown = e => { let cl = { left: -1e9, right: 1e9, top: -1e9, bottom: 1e9 }; for (let n = e; n && n !== root.parentElement; n = n.parentElement) if (S(n).overflowY !== 'visible') { const c = n.getBoundingClientRect(); cl = { left: Math.max(cl.left, c.left), right: Math.min(cl.right, c.right), top: Math.max(cl.top, c.top), bottom: Math.min(cl.bottom, c.bottom) }; } return cl; };
  const texts = []; const w = document.createTreeWalker(root, 4);
  while (w.nextNode()) { const n = w.currentNode, e = n.parentElement; if (!n.data.trim() || !vis(e) || e.closest('svg')) continue; const g = document.createRange(); g.selectNodeContents(n); const L = layer(e);
    const cl = shown(e);
    const rs = [...g.getClientRects()].map(b => { const l = Math.max(b.left, cl.left), r = Math.min(b.right, cl.right), t = Math.max(b.top, cl.top), u = Math.min(b.bottom, cl.bottom); return { left: l, right: r, top: t, bottom: u, width: r - l, height: u - t }; }).filter(b => b.width > 2 && b.height > 2); rs.forEach(b => texts.push({ e, b, L }));
    if (e.tagName === 'P' && e.childNodes.length === 1 && rs.length > 1 && rs[rs.length - 1].width < 34) say('외톨이 줄', e, `${rs[rs.length - 1].width.toFixed(0)}px`); }
  for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) { const a = texts[i], c = texts[j]; if (a.e === c.e || a.L !== c.L && a.L !== root) continue; if (a.L !== c.L) continue; const x = Math.min(a.b.right, c.b.right) - Math.max(a.b.left, c.b.left), y = Math.min(a.b.bottom, c.b.bottom) - Math.max(a.b.top, c.b.top); if (x > 2 && y > 6) say('글 겹침', a.e, c.e.textContent.trim().slice(0, 12)); }
  // 이웃의 면이 글을 가린 곳: 같은 층에서 뒤에 놓인 상자가 앞 글의 위로 올라앉은 자리. 뜬 것(메뉴 · 시트)은 층이 달라 세지 않는다.
  // 자리를 잡지 않은(static) 상자의 바탕은 글보다 먼저 칠해지므로, 자리를 잡았거나 flex 칸인 것만 본다
  const covers = (a, b) => { let p = a; while (!p.contains(b)) p = p.parentElement; const up = e => { while (e.parentElement !== p) e = e.parentElement; return e; }, x = up(a), y = up(b), dx = depth(x), dy = depth(y); return dx !== dy ? dx > dy : (dx > -1 || /flex|grid/.test(S(p).display)) && !!(y.compareDocumentPosition(x) & 4); };
  root.querySelectorAll('div, section, span, button, a, p').forEach(e => { const c = (S(e).backgroundColor.match(/[\d.]+/g) || [0, 0, 0, 0]).map(Number); if ((c.length > 3 ? c[3] : 1) < .5 || !vis(e) || e.closest('[data-free]')) return; const f = e.getBoundingClientRect(), k = shown(e), b = { left: Math.max(f.left, k.left), right: Math.min(f.right, k.right), top: Math.max(f.top, k.top), bottom: Math.min(f.bottom, k.bottom) }, L = layer(e);
    texts.forEach(t => { if (t.L !== L || e.contains(t.e) || t.e.contains(e)) return; const x = Math.min(b.right, t.b.right) - Math.max(b.left, t.b.left), y = Math.min(b.bottom, t.b.bottom) - Math.max(b.top, t.b.top); if (x > 2 && y > 5 && covers(e, t.e)) say('면이 글을 가림', t.e, `${y.toFixed(0)}`); }); });
  return [...new Set(out)];
};
// 자리 흔들림: 같은 화면의 여러 상태를 견준다. 같은 버튼 · 입력란은 상태가 바뀌어도 자리와 크기가 같아야 한다.
// 일부러 옮기거나 펼치는 것(열리는 메뉴, 늘어나는 검색란)만 data-moves로 뺀다.
window.uiStable = function (roots, name) {
  const out = [], at = r => { const R = r.getBoundingClientRect(); return [...r.querySelectorAll('button, a, input, [data-slot]')].map(e => { const b = e.getBoundingClientRect(); return { e, off: getComputedStyle(e).visibility === 'hidden' || b.width < 2 || !!e.closest('[data-moves]:not([data-moves="no"])'), v: [b.left - R.left, b.top - R.top, b.width, b.height].map(Math.round) }; }); };
  const A = at(roots[0]);
  roots.slice(1).forEach((r, i) => { const B = at(r); if (B.length !== A.length) return out.push([name, '자리 흔들림', '버튼 수가 다름', `${A.length} → ${B.length}`].join(' | '));
    A.forEach((a, j) => { const b = B[j]; if (a.off || b.off || !a.v.some((x, k) => Math.abs(x - b.v[k]) > 1)) return; out.push([name + '#0→' + (i + 1), '자리 흔들림', (a.e.getAttribute('aria-label') || a.e.textContent || a.e.placeholder || '').trim().slice(0, 18), `x y 폭 높이 ${a.v.join(' ')} → ${b.v.join(' ')}`].join(' | ')); }); });
  return out;
};
// 큰 글자 시험: 안드로이드의 비선형 글자 확대 표(androidx FontScaleConverterFactory, Apache-2.0)로 글자와 줄 높이를 키운다.
window.uiScale = function (root, k) {
  const F = [8, 10, 12, 14, 18, 20, 24, 30, 100], T = { 1.15: [9.2, 11.5, 13.8, 16.4, 19.8, 21.8, 25.2, 30, 100], 1.3: [10.4, 13, 15.6, 18.8, 21.6, 23.6, 26.4, 30, 100], 1.5: [12, 15, 18, 22, 24, 26, 28, 30, 100], 1.8: [14.4, 18, 21.6, 24.4, 27.6, 30.8, 32.8, 34.8, 100], 2: [16, 20, 24, 26, 30, 34, 36, 38, 100] }[k];
  const f = v => { let i = F.findIndex(x => x >= v); if (i < 1) i = 1; return T[i - 1] + (v - F[i - 1]) / (F[i] - F[i - 1]) * (T[i] - T[i - 1]); };
  [root, ...root.querySelectorAll('*')].filter(e => !e.closest('svg')).map(e => { const s = getComputedStyle(e), a = parseFloat(s.fontSize), l = parseFloat(s.lineHeight); return [e, a, l]; }).forEach(([e, a, l]) => { const b = f(a); e.style.fontSize = b + 'px'; if (l) e.style.lineHeight = l * b / a + 'px'; });
};
// 견본이 다 잡히는지 먼저 보고, 화면마다 재고, 같은 화면의 상태끼리 견준다. scale이 있으면 글자를 키운 뒤 잰다.
window.uiReport = function (scale) {
  const all = q => [...document.querySelectorAll(q)];
  const out = all('[data-bad]').filter(e => !uiCheck(e.firstElementChild, '견본').some(x => x.split(' | ')[1] === e.dataset.bad)).map(e => '견본 놓침 | ' + e.dataset.bad);
  // 옳은 견본: 이 규칙이 잡으면 안 되는 것
  out.push(...all('[data-ok]').filter(e => uiCheck(e.firstElementChild, '견본').some(x => x.split(' | ')[1] === e.dataset.ok)).map(e => '견본 잘못 잡음 | ' + e.dataset.ok));
  if (!uiStable(all('[data-sway]'), '견본').length) out.push('견본 놓침 | 자리 흔들림');
  const boards = all('[data-name]'); window.uiBig = !!scale; if (scale) boards.forEach(e => uiScale(e.firstElementChild, scale));
  boards.forEach(e => out.push(...uiCheck(e.firstElementChild, e.dataset.name)));
  const groups = new Set(boards.filter(e => e.dataset.name.includes('#')).map(e => e.dataset.name.split('#')[0]));
  groups.forEach(n => out.push(...uiStable(boards.filter(e => e.dataset.name.startsWith(n + '#')).map(e => e.firstElementChild), n)));
  return out.join('\n');
};
