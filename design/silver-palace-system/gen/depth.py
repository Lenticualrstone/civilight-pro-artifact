"""2판 깊이 부품 — 빛 하나 · 종이 두께 · 겹 그림자 · 음각 금속 테 · 스포트라이트 · 먼지 · 시차 · 층 펼쳐 보기.

1판은 모든 것이 한 평면이었다(사용자: 「너무 지나치게 평면 레이어」). 2판은 화면을 **무대의 층**으로 쌓는다.

  z0 바탕 판      — 숯빛 펠트 · 양피지 · 남색 · 허공. 결(grain) + 빛 하나의 감쇠 + 비네팅
  z1 무대 장식    — 장미창 · 천문 시계 · 궁전 실루엣. 아주 옅게, 천천히 돈다(180초 한 바퀴)
  z2 빛           — 스포트라이트 원뿔 · 먼지(빛 안에서만 보임)
  z3 종이 · 사진  — 두께(가장자리 한 줄) · 결 · 빛 쪽이 밝은 면 · 겹 그림자 · 핀 · 테이프 · 클립
  z4 금속 · 유리  — 음각 테(머리카락 선 두 줄 + 안쪽 그림자), 광택 그라디언트 없음
  z5 조작         — 단추 · 글자. 깨끗한 먹(장식 0) — 풍부함은 조작이 아니라 무대에

빛: 화면마다 하나, **왼쪽 위 30°**에서. 그림자는 오른쪽 아래로(x = 0.35 × y). 들림 단계 e0 놓임 · e1 핀 · e2 들림 · e3 끄는 중.
움직임: 화면마다 늘 도는 것 하나(먼지 · 장미창 · LS 흐름 · 모래시계)만, 밝기 깜빡임 없음. 동작 줄이기면 모두 멈춘 그림.
결 · 먼지 · 시차 · 펼쳐 보기 JS는 페이지에 한 번. 보이는 휴대폰만 돈다(IntersectionObserver).
"""

# ───────── CSS ─────────
CSS = r"""
/* ── 빛 · 그림자 토큰(휴대폰 color-scheme을 따름) ── */
.ph{--shc:light-dark(rgba(52,40,26,.20),rgba(0,0,0,.55));--shd:light-dark(rgba(52,40,26,.30),rgba(0,0,0,.72));
  --hi:light-dark(rgba(255,255,255,.55),rgba(255,255,255,.07));--lo:light-dark(rgba(60,44,24,.06),rgba(0,0,0,.22));
  --e0:0 .5px 0 var(--shd),0 1px 2px var(--shc);
  --e1:0 .5px 0 var(--shd),.35px 1px 2px var(--shc),1px 3px 6px -1px var(--shc),2.5px 7px 14px -4px var(--shc);
  --e2:0 .5px 0 var(--shd),1px 3px 6px -1px var(--shc),3px 10px 18px -4px var(--shc),7px 22px 36px -10px var(--shd);
  --e3:0 .5px 0 var(--shd),3px 10px 18px -4px var(--shc),9px 28px 44px -10px var(--shd),16px 48px 70px -24px var(--shd);
  --key:radial-gradient(130% 90% at 16% -6%,light-dark(rgba(255,252,244,.75),rgba(255,248,232,.075)),transparent 58%);
  --vig:light-dark(rgba(70,52,30,.13),rgba(0,0,0,.55))}
.ph.r-vault{--key:radial-gradient(70% 55% at 50% -4%,light-dark(rgba(255,255,255,.8),rgba(220,226,255,.10)),transparent 70%)}
.ph.r-brass,.ph.r-book{--key:radial-gradient(120% 90% at 20% -8%,light-dark(rgba(255,244,214,.7),rgba(255,214,150,.09)),transparent 60%)}

/* ── z0 바탕: 결 + 빛 하나 + 비네팅(모든 휴대폰) ── */
.ph{background-image:var(--key),var(--grain,none);background-size:100% 100%,180px 180px}
.ph::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;z-index:30;
  box-shadow:inset 0 0 70px -10px var(--vig),inset 0 0 0 1px light-dark(rgba(0,0,0,.06),rgba(255,255,255,.05))}
.wide .ph::after{box-shadow:inset 0 0 120px -20px var(--vig)}

/* ── z3 종이: 결 · 빛 쪽 밝음 · 두께 한 줄 · 겹 그림자(모든 휴대폰의 카드에) ── */
.card,.sheet,.dlg,.paper{background-image:linear-gradient(158deg,var(--hi),transparent 42%,var(--lo)),var(--fiber,none);background-size:100% 100%,240px 240px}
.card{box-shadow:var(--e1)}
.card.sf{box-shadow:var(--e0),inset 0 0 0 1px var(--hl)}
.sheet{box-shadow:0 -1px 0 var(--hi),0 -12px 34px -14px var(--shd)}
.dlg{box-shadow:var(--e3),inset 0 1px 0 var(--hi)}
.slot{box-shadow:inset 1px 2px 5px var(--shc),inset 0 0 0 .5px var(--shc)}
.fab{box-shadow:var(--e2)}
.torn,.tornb{background-image:linear-gradient(158deg,var(--hi),transparent 45%,var(--lo)),var(--fiber,none);background-size:100% 100%,240px 240px}
/* 찢긴 종이는 clip-path라 그림자를 감싸개(.sh)에 */
.sh{filter:drop-shadow(0 .5px 0 var(--shd)) drop-shadow(1.5px 4px 5px var(--shc))}
.sh.e2{filter:drop-shadow(0 .5px 0 var(--shd)) drop-shadow(5px 14px 14px var(--shd))}

/* ── 종이 부품 ── */
.ppr{position:absolute;background-color:var(--pp);color:var(--ppi);border-radius:2px;box-shadow:var(--e1);
  background-image:linear-gradient(158deg,var(--hi),transparent 42%,var(--lo)),var(--fiber,none);background-size:100% 100%,240px 240px;
  transition:box-shadow .26s var(--e-std),scale .26s var(--e-std),rotate .3s var(--e-std)}
.ppr::before{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;
  box-shadow:inset 0 -1px 0 light-dark(rgba(0,0,0,.08),rgba(0,0,0,.25)),inset 1px 0 0 var(--hi)}   /* 두께 — 아래 · 오른쪽 가장자리 한 줄 */
.ppr.curl::after{content:"";position:absolute;right:0;bottom:0;width:38%;height:28%;pointer-events:none;
  background:linear-gradient(135deg,transparent 55%,light-dark(rgba(0,0,0,.07),rgba(0,0,0,.28)) 100%)}   /* 모서리가 살짝 들림 */
.ppr.e0{box-shadow:var(--e0)}.ppr.e2{box-shadow:var(--e2)}
.photo{padding:6px 6px 5px;background-color:light-dark(#FDFCF8,#E9E6DE);color:#26262b}
.photo .img{display:block;width:100%;aspect-ratio:1/1.05;background:#2a2a30;position:relative;overflow:hidden;box-shadow:inset 0 0 0 .5px rgba(0,0,0,.4),inset 0 0 18px rgba(0,0,0,.5)}
.photo .cpt{display:block;margin-top:4px;padding-left:1px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:9px;letter-spacing:.02em;color:#3a3a40;font-family:var(--fs)}
/* 핀 · 테이프 · 클립 — 빛을 받는 작은 입체 */
.pin{position:absolute;width:9px;height:9px;border-radius:50%;z-index:2;
  background:radial-gradient(circle at 35% 30%,#fff8 0 18%,transparent 24%),var(--pc,#8E2A35);
  box-shadow:1.5px 3px 3px -1px rgba(0,0,0,.6),inset -1px -1.5px 2px rgba(0,0,0,.45)}
.pin::after{content:"";position:absolute;left:5px;top:7px;width:1px;height:6px;background:rgba(0,0,0,.35);transform:rotate(-24deg);transform-origin:top;filter:blur(.4px)}
.tape{position:absolute;width:42px;height:13px;z-index:2;background:light-dark(rgba(236,228,206,.78),rgba(205,196,172,.55));
  box-shadow:0 1px 2px rgba(0,0,0,.18);clip-path:polygon(2% 8%,98% 0,100% 92%,0 100%)}
.clip{position:absolute;width:10px;height:26px;z-index:2;border:1.5px solid light-dark(#7d7f87,#a6a9b2);border-radius:5px 5px 4px 4px;
  box-shadow:1px 2px 2px rgba(0,0,0,.4)}

/* ── z4 음각 금속 테(광택 그라디언트 없음 — 머리카락 선 두 줄 + 안쪽 그림자 + 솔결) ── */
.engr{position:relative;border-radius:var(--er,6px);
  box-shadow:0 0 0 .5px color-mix(in srgb,var(--mk) 80%,#000),0 0 0 2.5px color-mix(in srgb,var(--mk) 14%,transparent),0 0 0 3px color-mix(in srgb,var(--mk) 55%,transparent),
             inset 0 1px 0 color-mix(in srgb,var(--mk) 40%,transparent),inset 0 -1px 2px rgba(0,0,0,.35),var(--e1)}
.brush{background-image:repeating-linear-gradient(90deg,transparent 0 2px,light-dark(rgba(0,0,0,.025),rgba(255,255,255,.025)) 2px 3px),var(--fiber,none)}
.bezel{position:absolute;inset:0;pointer-events:none;border-radius:inherit;
  box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--mk) 70%,transparent),inset 0 0 0 4px color-mix(in srgb,var(--mk) 10%,transparent),inset 0 0 0 4.5px color-mix(in srgb,var(--mk) 45%,transparent),inset 0 6px 14px -6px rgba(0,0,0,.5)}

/* ── z2 빛: 스포트라이트 원뿔 · 빛 웅덩이 ── */
.cone{position:absolute;pointer-events:none;left:var(--cx,50%);top:-6%;width:var(--cw,70%);height:var(--ch,78%);translate:-50% 0;z-index:1;
  background:conic-gradient(at 50% 0,transparent calc(180deg - var(--ca,16deg)),var(--cc,rgba(232,236,255,.13)) 180deg,transparent calc(180deg + var(--ca,16deg)));
  filter:blur(6px);mix-blend-mode:screen;mask:linear-gradient(#000 20%,transparent 100%)}
.pool{position:absolute;pointer-events:none;width:var(--pw,70%);height:var(--ph,12%);left:var(--px,50%);top:var(--py,80%);translate:-50% -50%;z-index:1;
  background:radial-gradient(closest-side,var(--cc,rgba(232,236,255,.16)),transparent);filter:blur(3px)}
.lt .cone{mix-blend-mode:soft-light;--cc:rgba(255,255,255,.6)}
canvas.dust{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:3}

/* ── z1 무대 장식: 천천히 돎 ── */
@keyframes spin{to{rotate:360deg}}
.slow{animation:spin 180s linear infinite}.slow.r{animation-direction:reverse;animation-duration:240s}
.engraved{filter:drop-shadow(0 1px 0 var(--hi)) drop-shadow(0 -1px 0 var(--lo))}   /* 판에 새긴 선 */

/* ── LS 흐름: 끝 원 점선 위로 빛 점이 흐름 ── */
.lsf{fill:none;stroke:color-mix(in srgb,var(--ls) 85%,#fff);stroke-width:1.2;stroke-linecap:round;stroke-dasharray:2 7;animation:lsdash 1.6s linear infinite;opacity:.9}
@keyframes lsdash{to{stroke-dashoffset:-18}}
.lsdot{fill:var(--ls);filter:url(#f-ls)}

/* ── 들림 반응(누르면 · 끄는 중) ── */
.lift{cursor:grab;touch-action:none;user-select:none;-webkit-user-select:none}
.lift.up{scale:1.045;box-shadow:var(--e3)!important;z-index:9!important;rotate:0deg!important}
.lift.drag{cursor:grabbing;transition:none!important}
.snap{transition:translate .42s linear(0,0.18 7%,0.55 17%,0.86 28%,1.02 39%,1.06 47%,1.04 56%,1 70%,0.995 80%,1),scale .26s var(--e-std),box-shadow .26s var(--e-std)}

/* ── 시차: 층마다 --z, 손가락(포인터)에 따라 깊이만큼 ── */
.ph.live [data-z]{translate:calc(var(--mx,0) * var(--z,0) * -1.4px) calc(var(--my,0) * var(--z,0) * -1.1px);transition:translate .5s cubic-bezier(.2,0,0,1)}

/* ── 층 펼쳐 보기(해부도) ── */
.pf .xpb{position:absolute;right:0;top:-12px;z-index:4;font-size:11px;padding:2px 9px;border-radius:10px;border:1px solid var(--line,#ccc);background:var(--page,#fff);color:inherit;cursor:pointer}
.ph{transition:transform .7s cubic-bezier(.2,0,0,1)}
.ph.xp{isolation:auto!important;transform:perspective(1400px) rotateX(56deg) rotateZ(-30deg) scale(.6);transform-origin:50% 50%;transform-style:preserve-3d;overflow:visible!important}
.ph.xp .scr{transform-style:preserve-3d;overflow:visible!important}
.ph.xp::after{opacity:0}
.pf:has(.ph.xp){z-index:5;position:relative}
.ph.xp [data-z]{translate:0 0 calc(var(--z,0) * 34px)!important;transition:translate .7s cubic-bezier(.2,0,0,1)}
.ph.xp [data-zl]::before{content:attr(data-zl);position:absolute;left:-4px;top:-4px;translate:-100% -100%;font:500 10px/1 var(--fs);white-space:nowrap;
  background:#111;color:#fff;padding:2px 6px;border-radius:8px;z-index:50}
.ph [data-zl]::before{content:none}
.ph.xp [data-zl]{outline:1px dashed color-mix(in srgb,var(--ac) 50%,transparent);outline-offset:2px}

/* ── 표: 층 명세 ── */
table.lay{border-collapse:collapse;font-size:12.5px;margin-top:10px;width:100%}
table.lay td,table.lay th{border-top:1px solid var(--line,#ddd);padding:5px 8px;text-align:left;vertical-align:top}
table.lay th{font-weight:600;color:var(--ink2,#666);font-size:11.5px}
table.lay code{font-size:11.5px}

@media (prefers-reduced-motion:reduce){.slow,.lsf{animation:none}.ph.live [data-z]{translate:none}}
body.rm .slow,body.rm .lsf{animation:none}body.rm .ph.live [data-z]{translate:none}
"""

# 페이지에 한 번 — LS 빛 점 번짐(고유 id)
DEFS = ('<svg class="sym" aria-hidden="true" width="0" height="0"><defs>'
        '<filter id="f-ls" x="-3" y="-3" width="7" height="7"><feGaussianBlur stdDeviation="1.6" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs></svg>')

# ───────── JS ─────────
JS = r"""
(() => {
  const rm = () => document.body.classList.contains('rm') || matchMedia('(prefers-reduced-motion: reduce)').matches;
  // 결 두 장을 한 번만 만든다(그림 파일 없이) — grain = 고운 점, fiber = 종이 섬유
  const mk = (w, f) => { const c = document.createElement('canvas'); c.width = c.height = w; const g = c.getContext('2d'); f(g, w); return c.toDataURL('image/png'); };
  const grain = mk(180, (g, w) => { const d = g.createImageData(w, w); for (let i = 0; i < d.data.length; i += 4) { const v = Math.random() < .5 ? 0 : 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = Math.random() * 15; } g.putImageData(d, 0, 0); });
  const fiber = mk(240, (g, w) => { for (let i = 0; i < 260; i++) { const x = Math.random() * w, y = Math.random() * w, a = Math.random() * Math.PI, l = 3 + Math.random() * 9;
      g.strokeStyle = Math.random() < .5 ? 'rgba(90,70,40,.10)' : 'rgba(255,255,255,.16)'; g.lineWidth = .5 + Math.random() * .5; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * l * .5 + 1, y + Math.sin(a) * l * .5, x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
    const d = g.getImageData(0, 0, w, w); for (let i = 0; i < d.data.length; i += 4) { if (Math.random() < .08) { d.data[i + 3] = Math.max(d.data[i + 3], 10); } } g.putImageData(d, 0, 0); });
  document.documentElement.style.setProperty('--grain', `url(${grain})`);
  document.documentElement.style.setProperty('--fiber', `url(${fiber})`);

  // 보이는 휴대폰만
  const vis = new Set();
  const io = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting ? vis.add(e.target) : vis.delete(e.target)), { rootMargin: '120px' });
  document.querySelectorAll('.ph').forEach((p) => io.observe(p));

  // 먼지 — 빛 원뿔 안에서만 보이는 고운 점. data-n 개수, data-cx · data-cw 원뿔 가운데 · 폭(비율)
  const dusts = [...document.querySelectorAll('canvas.dust')].map((c) => {
    const n = +(c.dataset.n || 26), cx = +(c.dataset.cx || .5), cw = +(c.dataset.cw || .5), col = c.dataset.col || '236,238,255';
    const ps = Array.from({ length: n }, () => ({ x: Math.random(), y: Math.random(), r: .5 + Math.random() * 1.3, v: .006 + Math.random() * .012, ph: Math.random() * 6.28, a: .25 + Math.random() * .55 }));
    return { c, ph: c.closest('.ph'), ps, cx, cw, col, w: 0, h: 0 };
  });
  let last = performance.now();
  const loop = (now) => {
    const dt = Math.min(.05, (now - last) / 1000); last = now; const still = rm();
    for (const d of dusts) {
      if (!vis.has(d.ph)) continue;
      const r = d.c.getBoundingClientRect(), dpr = Math.min(2, devicePixelRatio || 1);
      if (d.w !== r.width || d.h !== r.height) { d.w = r.width; d.h = r.height; d.c.width = r.width * dpr; d.c.height = r.height * dpr; }
      const g = d.c.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, d.w, d.h);
      for (const p of d.ps) {
        if (!still) { p.y -= p.v * dt; p.x += Math.sin(now / 2400 + p.ph) * .0016; if (p.y < -.02) { p.y = 1.02; p.x = d.cx + (Math.random() - .5) * d.cw * 1.4; } }
        const half = d.cw * (.25 + p.y * .75) / 2, off = Math.abs(p.x - d.cx) / Math.max(.01, half), k = Math.max(0, 1 - off * off) * (1 - p.y * .35);
        if (k <= .01) continue;
        g.fillStyle = `rgba(${d.col},${(p.a * k).toFixed(3)})`; g.beginPath(); g.arc(p.x * d.w, p.y * d.h, p.r, 0, 6.283); g.fill();
      }
    }
    requestAnimationFrame(loop);
  };
  if (dusts.length) requestAnimationFrame(loop);

  // 시차 — .ph.live 위에서 포인터를 따라(앱에서는 기기 기울기 DeviceTilt)
  document.querySelectorAll('.ph.live').forEach((p) => {
    p.addEventListener('pointermove', (e) => { if (rm() || p.classList.contains('xp')) return; const r = p.getBoundingClientRect();
      p.style.setProperty('--mx', (((e.clientX - r.left) / r.width) * 2 - 1).toFixed(3)); p.style.setProperty('--my', (((e.clientY - r.top) / r.height) * 2 - 1).toFixed(3)); });
    p.addEventListener('pointerleave', () => { p.style.setProperty('--mx', 0); p.style.setProperty('--my', 0); });
  });

  // 들림 · 끌어 놓기 — [data-drag] 카드를 [data-slot]에 놓으면 스프링으로 맞물림, data-ok="빈 자리 id"
  document.querySelectorAll('.lift').forEach((el) => {
    let sx = 0, sy = 0, dx = 0, dy = 0, on = false;
    el.addEventListener('pointerdown', (e) => { on = true; el.setPointerCapture(e.pointerId); sx = e.clientX; sy = e.clientY; el.classList.add('up'); el.classList.remove('snap');
      if (el.dataset.drag != null) el.classList.add('drag'); });
    el.addEventListener('pointermove', (e) => { if (!on || el.dataset.drag == null) return; const s = el.closest('.ph').getBoundingClientRect().width / el.closest('.ph').offsetWidth;
      dx = (e.clientX - sx) / s; dy = (e.clientY - sy) / s; el.style.translate = `${dx}px ${dy}px`; });
    const up = () => { if (!on) return; on = false; el.classList.remove('up', 'drag'); el.classList.add('snap');
      if (el.dataset.drag == null) return;
      const ph = el.closest('.ph'), slot = el.dataset.ok && ph.querySelector(`[data-slot="${el.dataset.ok}"]`);
      if (slot) { const a = el.getBoundingClientRect(), b = slot.getBoundingClientRect(), s = a.width / el.offsetWidth;
        const hit = Math.hypot(a.x + a.width / 2 - b.x - b.width / 2, a.y + a.height / 2 - b.y - b.height / 2) < 60 * s;
        if (hit) { const tx = dx + (b.x + b.width / 2 - a.x - a.width / 2) / s, ty = dy + (b.y + b.height / 2 - a.y - a.height / 2) / s;
          el.style.translate = `${tx}px ${ty}px`; el.style.rotate = '0deg'; ph.classList.add('solved'); ph.dispatchEvent(new CustomEvent('solved')); return; } }
      el.style.translate = '0px 0px'; dx = dy = 0; };
    el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up);
  });
  document.addEventListener('click', (e) => { const b = e.target.closest('[data-reset]'); if (!b) return; const ph = b.closest('.pf').querySelector('.ph');
    ph.classList.remove('solved'); ph.querySelectorAll('.lift').forEach((l) => { l.style.translate = '0px 0px'; l.style.rotate = ''; }); });

  // 층 펼쳐 보기
  document.addEventListener('click', (e) => { const b = e.target.closest('.xpb'); if (!b) return; const ph = b.closest('.pf').querySelector('.ph');
    const on = ph.classList.toggle('xp'); b.textContent = on ? '층 접기' : '층 펼쳐 보기'; b.setAttribute('aria-pressed', on); });
})();
"""


# ───────── Python 도우미 ─────────
def layer(html, z, label="", cls="", style=""):
    """깊이 층 하나. z = 0‥5, label = 펼쳐 볼 때 붙는 이름."""
    zl = f' data-zl="{label}"' if label else ""
    return f'<div class="lyr {cls}" data-z style="--z:{z};position:absolute;inset:0;{style}"{zl}>{html}</div>'


def dust(n=26, cx=.5, cw=.55, col="236,238,255"):
    return f'<canvas class="dust" data-n="{n}" data-cx="{cx}" data-cw="{cw}" data-col="{col}" aria-hidden="true"></canvas>'


def cone(cx="50%", cw="70%", ch="80%", ca="16deg", cc=""):
    c = f";--cc:{cc}" if cc else ""
    return f'<i class="cone" aria-hidden="true" style="--cx:{cx};--cw:{cw};--ch:{ch};--ca:{ca}{c}"></i>'


def pool(px="50%", py="80%", pw="70%", ph="12%", cc=""):
    c = f";--cc:{cc}" if cc else ""
    return f'<i class="pool" aria-hidden="true" style="--px:{px};--py:{py};--pw:{pw};--ph:{ph}{c}"></i>'


def lsflow(d, dur=2.4, w=300, h=620, dots=1, end=True):
    """LS 흐름 — 끝 원 점선 위로 흐르는 빛 점. d = SVG path(휴대폰 좌표)."""
    dot = "".join(f'<circle class="lsdot" r="2.1"><animateMotion dur="{dur}s" begin="{-i * dur / max(1, dots)}s" repeatCount="indefinite" path="{d}"/></circle>'
                  for i in range(dots))
    import re
    nums = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", d)]
    ends = ""
    if end and len(nums) >= 4:
        ends = (f'<circle cx="{nums[0]}" cy="{nums[1]}" r="2.6" fill="var(--bg)" stroke="var(--ls)" stroke-width="1"/>'
                f'<circle cx="{nums[-2]}" cy="{nums[-1]}" r="2.6" fill="var(--bg)" stroke="var(--ls)" stroke-width="1"/>')
    return (f'<svg class="lsw" viewBox="0 0 {w} {h}" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible" aria-hidden="true">'
            f'<path class="lsf" d="{d}"/>{dot}{ends}</svg>')


def xp_button():
    return '<button type="button" class="xpb" aria-pressed="false">층 펼쳐 보기</button>'


def lay_table(rows):
    """층 명세 — (층, 재질, 빛 · 그림자, 움직임, 앱 구현)."""
    head = "<tr><th>층</th><th>재질</th><th>빛 · 그림자</th><th>움직임</th><th>앱(Compose)</th></tr>"
    return '<table class="lay">' + head + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"
