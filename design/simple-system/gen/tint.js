/* 색을 끊김 없이 잇는 셈(tint.py와 같은 식). sRGB로 곧게 섞으면 사이가 탁해지고 마디가 보인다. OKLab에서 매끈한 고리(Catmull-Rom)로 잇는다 */
const Tint = (() => {
 const lin = v => v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4, srgb = v => { v = Math.max(0, Math.min(1, v)); return v <= .0031308 ? 12.92 * v : 1.055 * v ** (1 / 2.4) - .055; };
 const lab = c => { const [r, g, b] = c.map(lin), l = Math.cbrt(.4122214708 * r + .5363325363 * g + .0514459929 * b), m = Math.cbrt(.2119034982 * r + .6806995451 * g + .1073969566 * b), s = Math.cbrt(.0883024619 * r + .2817188376 * g + .6299787005 * b); return [.2104542553 * l + .7936177850 * m - .0040720468 * s, 1.9779984951 * l - 2.4285922050 * m + .4505937099 * s, .0259040371 * l + .7827717662 * m - .8086757660 * s]; };
 const rgb = ([L, a, b]) => { const l = (L + .3963377774 * a + .2158037573 * b) ** 3, m = (L - .1055613458 * a - .0638541728 * b) ** 3, s = (L - .0894841775 * a - 1.2914855480 * b) ** 3; return [4.0767416621 * l - 3.3077115913 * m + .2309699292 * s, -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s, -.0041960863 * l - .7034186147 * m + 1.7076147010 * s].map(srgb); };
 const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255);
 /* 색 몇 개([r,g,b] 0–1)를 고리로 이은 띠의 마디 n개. 끝과 처음이 이어진다 */
 const ring = (cs, n) => { const P = cs.map(lab), k = P.length, out = new Float32Array(n * 3); for (let j = 0; j < n; j++) { const z = j / n * k, i = Math.floor(z), f = z - i, [p, q, r, s] = [-1, 0, 1, 2].map(d => P[(i + d + k) % k]); out.set(rgb([0, 1, 2].map(c => .5 * (2 * q[c] + (r[c] - p[c]) * f + (2 * p[c] - 5 * q[c] + 4 * r[c] - s[c]) * f * f + (3 * q[c] - p[c] - 3 * r[c] + s[c]) * f * f * f))), j * 3); } return out; };
 return { lab, rgb, hex, ring };
})();
