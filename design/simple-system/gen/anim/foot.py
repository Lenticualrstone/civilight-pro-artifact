"""각주: 읽기(풍선) · 적기(키보드 위 막대의 자리) · 넣기 · 목록의 번호로 본문에 돌아오기. 모양은 more.balloon · fnbar · fnrow."""
import flow   # kit보다 먼저. flow · home · glow · sep이 서로를 부르므로 순서가 바뀌면 빈 sep을 읽는다
from anim.kit import *
import extra as x, more as m
SU = lambda k, n: f'<span class="su" role="button" tabindex="0" data-k="{k}" aria-label="각주 {n}"><i></i><b>{n}</b></span>'
def rowof(k, n, t):
    return f'<div class="fnr" data-k="{k}" style="flex: none">' + m.fnrow(n, t).replace('<button type="button" aria-label="본문의', '<button type="button" class="nb" aria-label="본문의', 1).replace('<button type="button" style="border: 0; background: none; font: inherit; color: inherit; padding: 0; margin: 0; text-align: left; cursor: pointer; display: block', '<button type="button" class="fr" style="border: 0; background: none; font: inherit; color: inherit; padding: 0; margin: 0; text-align: left; cursor: pointer; display: block', 1) + "</div>"
def html():
    p = para(f'등대선 「여름별」{SU("a", 1)}의 막내. 안개 속에서 들리는 목소리{SU("b", 2)}에 가장 먼저 대답하고 싶어 한다.').replace("<p ", '<p class="tx0" ', 1)
    img = col('<div style="height: 120px; box-sizing: border-box; background: var(--fill); border-radius: 24px; display: flex; align-items: center; justify-content: center">' + I("image", 28, "sub") + "</div>" + sub("여름별의 갑판"), 4, "flex: none")
    ls = col(h2("각주") + "".join(rowof(*r) for r in (("a", *m.FN[0]), ("b", *m.FN[1]))), st="flex: none").replace("<div ", '<div class="fl" ', 1)
    bl = m.balloon("1", m.FN[0][1], "position: absolute; left: 0; top: 0; z-index: 3; visibility: hidden; width: 320px; cursor: pointer; ").replace("<section ", '<section class="bl" inert ', 1)
    a, b, c = m.fnbar("1", "").partition('<div role="textbox"'); a = a.replace("<footer ", '<div class="eb" ', 1).replace('min-height: 64px; box-sizing: border-box; padding: 8px 24px', "position: absolute; left: 0; right: 0; bottom: 0; visibility: hidden; min-height: 64px; box-sizing: border-box; padding: 8px 24px"); ok = c[c.index("<button"):].replace("</footer>", "</div>").replace("<button ", '<button class="ok" ', 1)
    a = a.replace("<button ", '<button class="dl" ', 1).replace('<div style="padding: 12px 12px 12px 0">', '<div class="en" style="padding: 12px 12px 12px 0">')
    eb = a + f'<textarea class="ta" rows="1" aria-label="각주 내용" placeholder="각주 내용" style="{m.FT}flex: 1 1 0; min-width: 0; height: 48px; box-sizing: border-box; border: 0; padding: 12px 0; margin: 0; background: transparent; color: var(--on); font-family: inherit; resize: none; display: block; outline: none"></textarea>' + ok
    tb = s.blocktools().replace("<footer ", '<div class="tb" ', 1).replace("</footer>", "</div>").replace("flex: none; padding: 4px 8px", "position: absolute; left: 0; right: 0; bottom: 0; visibility: hidden; padding: 4px 8px")
    ft = f'<div class="ft0 cmp" inert style="position: absolute; left: 0; right: 0; bottom: 0; height: 64px; z-index: 4; visibility: hidden; background: var(--bg)">{tb}{eb}</div>'
    return s.main(s.cbar("", s.acts()) + scroll(s.person() + s.props() + col(h2("소개") + p, st="flex: none") + col(x.quote("이건… 제 발자국이 아니에요.", "1장 · 첫 번째 등"), st="flex: none") + col(img + s.adds(), st="flex: none") + ls + col(h2("관계", icon("plus", "관계 추가", 20, "sub"), "min-height: 48px") + s.rels(), st="flex: none") + col(h2("백링크") + s.seen(), st="flex: none") + bl, cls="list", st="position: relative") + ft)
CSS_ = """
.su{position:relative;font-size:13px;line-height:0;vertical-align:super;color:var(--link);font-weight:600;cursor:pointer;white-space:nowrap}.su::after{content:"";position:absolute;left:50%;top:50%;width:48px;height:48px;margin:-24px 0 0 -24px}
.su i{font-style:normal}.su b{font-weight:600;border-radius:4px;--m:color-mix(in srgb,var(--p1) calc(var(--q,0)*100%),transparent);background:var(--m);box-shadow:0 0 0 2px var(--m)}
.car{display:inline-block;width:2px;height:20px;background:var(--accent);vertical-align:-4px;margin:0 -1px;pointer-events:none}.car.off{visibility:hidden}.su+.car{margin:0 -3px 0 1px}.ta::placeholder{color:var(--sub);opacity:1}.tx0{cursor:text}
"""
JS = lambda: ASK() + "const ROW = " + json.dumps(rowof("K", "9", "내용"), ensure_ascii=False) + ";" + r"""
const mix = (paint, v = 0) => { const e = document.createElement('i'); let n = 0, off = 0; K.set(e, { s: v }); const now = () => paint(K.get(e).s); now(); return { set(a) { K.set(e, { s: a }); now(); }, to(a, c) { const me = ++n; off = off || K.every(now); const p = K.to(e, { s: a }, c); now(); return p.then(() => { if (me === n) { off && off(); off = 0; now(); } }); } }; };
const sc = K.$('.list'), pr = K.$('.tx0'), ul = K.$('.fl'), bl = K.$('.bl'), ft = K.$('.ft0'), tb = K.$('.tb'), eb = K.$('.eb'), en = K.$('.en'), ta = K.$('.ta'), dl = K.$('.dl'), W = stage.offsetWidth;
const T = { a: K.$('.fnr[data-k=a] p').textContent, b: K.$('.fnr[data-k=b] p').textContent }; let cur = null, ed = null, fresh = false, seq = 0, id = 0, shut = 0, tk = 0, mode = '', gliding = false, hot = null;
const num = k => K.$(`.su[data-k="${k}"]`), row = k => K.$(`.fnr[data-k="${k}"]`), nth = k => K.$('b', num(k)).textContent, bn = bl.children[0], bt = bl.children[1];
/* 번호는 글의 차례대로. 나란하면 뒤 번호 앞에 쉼표, 목록도 같은 차례 */
const count = () => { const q = K.$$('.su'); q.forEach((e, i) => { let p = e.previousSibling; while (p && (p.nodeType === 3 ? !p.data : p.classList.contains('car'))) p = p.previousSibling; K.$('i', e).textContent = p && p.nodeType === 1 && p.classList.contains('su') ? ',' : ''; K.$('b', e).textContent = i + 1; e.setAttribute('aria-label', '각주 ' + (i + 1)); const r = row(e.dataset.k); if (r) { K.$('.nb span', r).textContent = i + 1; ul.appendChild(r); } }); };
/* 눌린 번호의 옅은 면. 자리를 차지하지 않는다 */
const Q = new WeakMap(), qof = e => { if (!Q.has(e)) Q.set(e, mix(v => e.style.setProperty('--q', Math.max(0, Math.min(1, v)).toFixed(3)))); return Q.get(e); }, lit = k => { hot = k; K.$$('.su').forEach(e => qof(e).to(e.dataset.k === k ? 1 : 0, 'base')); };
/* 번호가 든 줄: 문단의 몇째 줄인지로 잰다 */
const where = k => { const q = K.box(sc), b = K.box(K.$('b', num(k))), t = K.box(pr).y, i = Math.max(0, Math.floor((b.cy - t) / 28)), y = t - q.y + sc.scrollTop + i * 28; return { cx: b.cx - q.x, t: y, b: y + 28 }; };
const bar = () => mode ? ft.offsetHeight : 0;
const fit = mix(v => { bl.style.height = v + 'px'; }, 56);
const open = k => { if (cur === k) { close(); return; } if (ed) save(); const was = cur; cur = k; id++; lit(k); bn.textContent = nth(k); bt.textContent = T[k] || '내용 없음'; bt.style.color = T[k] ? '' : 'var(--sub)'; bl.style.height = 'auto'; const h = bl.offsetHeight, w = bl.offsetWidth, a = where(k), x = Math.max(12, Math.min(W - 12 - w, a.cx - w / 2)), up = a.b + 8 + h > sc.scrollTop + sc.clientHeight - bar() - 8, y = up ? a.t - 8 - h : a.b + 8;
 bl.inert = false; bl.setAttribute('aria-label', '각주 ' + nth(k));
 if (was) { fit.to(h, 'base'); K.to(bl, { x, y }, 'base'); [bn, bt].forEach(e => { K.set(e, { o: K.calm ? 1 : 0 }); K.to(e, { o: 1 }, 'fast'); }); K.say('닫히지 않고 그 번호로 옮겨 감', '다른 각주로 바뀜'); return; }
 fit.set(h); const hid = bl.style.visibility !== 'visible'; bl.style.visibility = 'visible'; bl.style.transformOrigin = `${a.cx - x}px ${up ? h + 8 : -8}px`; K.set(bl, hid ? { x, y, s: K.calm ? 1 : .2, o: 0 } : { x, y }); K.to(bl, { s: 1 }, [1, 700]); K.to(bl, { o: 1 }, 'fast'); K.say('번호가 든 줄 바로 아래 · 본문은 그대로'); };
const close = () => { if (!cur) return; cur = null; lit(ed); id++; const me = ++shut; bl.inert = true; K.to(bl, { s: K.calm ? 1 : .4, o: 0 }, 'fast').then(() => { if (me !== shut || cur) return; bl.style.visibility = 'hidden'; K.set(bl, { s: 1 }); }); };
const glide = y => { const me = ++tk, a = sc.scrollTop, b = Math.max(0, Math.min(sc.scrollHeight - sc.clientHeight, y)); if (Math.abs(a - b) < 2) return Promise.resolve(true); gliding = true; return K.tween(420, p => { if (me === tk) sc.scrollTop = a + (b - a) * p; }, K.ease.io).then(() => { if (me === tk) gliding = false; return me === tk; }); };
const back = k => { close(); if (ed) save(); K.say('본문의 그 번호로 · 잠깐 밝아짐'); glide(where(k).t - sc.clientHeight * .45).then(ok => { if (!ok) return; K.buzz(); lit(k); const me = id; K.after(900, () => { if (me === id && !cur && !ed) lit(null); }); }); };
/* 아래 막대: 블록 막대와 각주 적기가 같은 자리에서 교대한다 */
const show = m => { const was = mode; mode = m; ft.inert = !m; tb.inert = m !== 'tb'; eb.inert = m !== 'eb'; const H = m === 'eb' ? eb.offsetHeight : 64; if (m) { ft.style.height = H + 'px'; if (ft.style.visibility !== 'visible') { ft.style.visibility = 'visible'; K.set(ft, { y: K.calm ? 0 : H, o: K.calm ? 0 : 1 }); } K.to(ft, { y: 0, o: 1 }, 'base'); }
 [[tb, 'tb'], [eb, 'eb']].forEach(([e, n]) => { const on = m === n; if (on) { e.style.visibility = 'visible'; if (!was) K.set(e, { o: 1 }); else { K.set(e, { o: K.get(e).o >= 1 && was !== n ? 0 : K.get(e).o }); K.to(e, { o: 1 }, 'fast'); } } else if (m) K.to(e, { o: 0 }, 'fast').then(() => { if (mode !== n) e.style.visibility = 'hidden'; }); });
 if (!m && was) K.to(ft, { y: K.calm ? 0 : ft.offsetHeight, o: K.calm ? 0 : 1 }, 'base').then(() => { if (!mode) { ft.style.visibility = 'hidden'; tb.style.visibility = eb.style.visibility = 'hidden'; } }); sc.style.paddingBottom = 16 + (m ? H : 0) + 'px'; };
const size = () => { ta.style.height = '48px'; ta.style.height = Math.min(120, Math.max(48, ta.scrollHeight)) + 'px'; ta.style.overflowY = ta.scrollHeight > 120 ? 'auto' : 'hidden'; if (mode === 'eb') { ft.style.height = eb.offsetHeight + 'px'; sc.style.paddingBottom = 16 + eb.offsetHeight + 'px'; } };
const keep = k => { const a = where(k), low = sc.scrollTop + sc.clientHeight - bar() - 16; if (a.b > low) glide(sc.scrollTop + a.b - low + 40); else if (a.t < sc.scrollTop + 16) glide(a.t - 40); };
const car = document.createElement('span'); car.className = 'car off'; car.setAttribute('aria-hidden', 'true');
const caret = on => car.classList.toggle('off', !on || !!ed);
const edit = (k, neu, from) => { const src = from && K.box(from); close(); if (ed) save(); ed = k; fresh = !!neu; id++; dl.style.display = neu ? 'none' : 'flex'; en.firstElementChild.textContent = nth(k); ta.value = T[k] || ''; show('eb'); size(); caret(false); lit(k); keep(k);
 if (src && !K.calm) { const b = K.box(en); [en, ta].forEach(e => { K.set(e, { x: src.x - b.x, y: src.y - b.y - 12 - K.get(ft).y }); K.to(e, { x: 0, y: 0 }, 'base'); }); }
 K.say(neu ? '막대가 있던 바로 그 자리에서 각주 적기' : '글이 그대로 아래 막대로'); };
const addRow = k => { const w = document.createElement('div'); w.innerHTML = ROW; const r = w.firstElementChild, next = [ul.nextElementSibling, ul.nextElementSibling && ul.nextElementSibling.nextElementSibling].filter(Boolean); r.dataset.k = k; K.$('p', r).textContent = T[k]; K.flip(next, () => { ul.appendChild(r); count(); }); K.set(r, { o: 0 }); K.to(r, { o: 1 }, 'fast'); };
const drop = k => { const e = num(k), r = row(k), next = [ul.nextElementSibling, ul.nextElementSibling.nextElementSibling]; car.remove(); e.after(car); e.remove(); delete T[k]; if (r) K.flip(next, () => r.remove()); count(); };
const save = () => { const k = ed, t = ta.value.trim(); if (!k) return; ed = null; const gone = !t && fresh; if (gone) drop(k); else { T[k] = t; if (row(k)) K.$('.fr p', row(k)).textContent = t || '내용 없음'; else addRow(k); car.remove(); num(k).after(car); } lit(null); ta.blur(); show('tb'); caret(true); K.say(gone ? '비운 채 닫으면 번호까지 빠짐' : '저장 · 커서는 번호 뒤로'); };
/* 글을 누른 자리에 커서. 글자마다 네모를 재서 가장 가까운 틈을 찾는다 */
const put = e => { const [px, py] = [e.clientX, e.clientY]; let best = null, d0 = 1e9; car.remove(); pr.normalize(); for (const n of [...pr.childNodes]) { if (n.nodeType !== 3) continue; for (let i = 0; i < n.length; i++) { const g = document.createRange(); g.setStart(n, i); g.setEnd(n, i + 1); const b = g.getBoundingClientRect(); [[b.left, i], [b.right, i + 1]].forEach(([x, j]) => { const d = Math.abs(x - px) + Math.max(0, b.top - py, py - b.bottom) * 9; if (d < d0) { d0 = d; best = [n, j]; } }); } } if (!best) return; const [n, j] = best; if (j >= n.length) n.after(car); else if (!j) n.before(car); else n.splitText(j).before(car); };
let at = null; K.on(pr, 'pointerdown', e => { at = { clientX: e.clientX, clientY: e.clientY }; });
K.on(pr, 'click', e => { const u = e.target.closest('.su'); e.stopPropagation(); if (u) { open(u.dataset.k); return; } if (cur) { close(); return; } if (ed) { save(); return; } if (!at) return; put(at); show('tb'); caret(true); K.say('누른 자리에 커서 · 아래에 블록 막대'); });
K.on(pr, 'keydown', e => { const u = e.target.closest('.su'); if (u && e.key === 'Enter') open(u.dataset.k); });
K.on(ul, 'click', e => { const r = e.target.closest('.fnr'); if (!r) return; e.stopPropagation(); if (e.target.closest('.nb')) back(r.dataset.k); else edit(r.dataset.k, false, K.$('.nb span', r)); });
K.on(bl, 'click', e => { e.stopPropagation(); if (cur) edit(cur, false, bn); });
const [, , bNote, , bShut] = K.$$('button', tb); K.on(bNote, 'click', e => { e.stopPropagation(); if (!car.isConnected) return; close(); const k = 'n' + ++seq, w = document.createElement('div'); w.innerHTML = '<span class="su" role="button" tabindex="0" data-k="' + k + '"><i></i><b></b></span>'; car.before(w.firstElementChild); T[k] = ''; count(); K.buzz(); edit(k, true); });
K.on(bShut, 'click', e => { e.stopPropagation(); show(''); caret(false); car.remove(); }); K.$$('button', tb).forEach(b => b !== bNote && b !== bShut && K.on(b, 'click', e => { e.stopPropagation(); K.say('이 시안에서는 각주와 닫기만'); }));
K.on(ft, 'click', e => e.stopPropagation()); K.on(K.$('.ok'), 'click', save); K.on(ta, 'input', size);
K.on(dl, 'click', () => { const k = ed; if (!k) return; const go = () => { ed = null; drop(k); lit(null); show('tb'); caret(true); K.say('번호와 내용이 함께 빠짐'); }; ta.value.trim() ? ask(`각주 ${nth(k)} 삭제`, '본문의 번호도 함께 · 이 페이지에서만', '삭제').then(v => v && ed === k && go()) : go(); });
K.on(stage, 'click', e => { if (e.target.closest('[role=dialog]:not(.bl)')) return; if (cur) close(); else if (ed) save(); });
K.on(document, 'keydown', e => { if (e.key !== 'Escape') return; if (cur) close(); else if (ed) save(); });
K.on(sc, 'scroll', () => { if (cur && !gliding) close(); }, { passive: true }); ['wheel', 'pointerdown'].forEach(t => K.on(sc, t, () => { tk++; gliding = false; }, { passive: true }));
"""
DEMO = r"""
const n = k => `.su[data-k="${k}"]`, end = () => { const b = K.box(K.$('.tx0')), g = document.createRange(), t = K.$('.tx0').lastChild; g.setStart(t, t.length - 1); g.setEnd(t, t.length); const q = g.getBoundingClientRect(), r = K.$('.tx0').getBoundingClientRect(); return [b.x + (q.right - r.left) * b.w / r.width - 1, b.y + (q.top - r.top) * b.h / r.height + 10]; };
await D.wait(300); await D.tap(n('a')); D.mark('풍선'); await D.wait(1000); await D.tap(n('b')); D.mark('다음 각주'); await D.wait(1000); await D.tap([420, 90]); D.mark('닫힘'); await D.wait(500);
await D.tap(end()); D.mark('막대'); await D.wait(500); await D.tap(K.$$('.tb button')[2]); D.mark('넣기'); await D.wait(500);
const ta = K.$('.ta'); for (const v of ['들은', '들은 사람은', '들은 사람은 하늬', '들은 사람은 하늬뿐이다.']) { ta.value = v; ta.dispatchEvent(new Event('input', { bubbles: true })); await D.wait(130); } await D.wait(300); await D.tap('.ok'); D.mark('완료'); await D.wait(700); await D.tap(K.$$('.tb button')[4]); await D.wait(400);
await D.scroll('.list', 330, 700); D.mark('목록'); await D.wait(300); await D.tap('.fnr:last-child .nb'); await D.wait(500); D.mark('본문으로'); await D.wait(1100); await D.tap(n('a')); await D.wait(600); await D.tap('.bl'); D.mark('풍선의 글'); await D.wait(900); await D.tap('.ok'); await D.wait(400); await D.tap(K.$$('.tb button')[4]); await D.wait(500);
"""
def make(id, title): return board(id, title, html, JS(), DEMO, CSS_, note="번호 누르기 · 본문을 누르면 아래 막대에 각주 · 목록의 번호는 본문으로")
BOARD = make("Foot", "각주")
BOARDS = [("각주", [BOARD])]
