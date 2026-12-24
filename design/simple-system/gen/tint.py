"""색을 끊김 없이 잇는 셈. 이웃한 두 색을 sRGB로 곧게 섞으면 사이가 탁해지고 마디가 보인다. OKLab에서 매끈한 곡선(Catmull-Rom)으로 잇는다."""
def _lin(v): return v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
def _srgb(v): v = max(0, min(1, v)); return 12.92 * v if v <= .0031308 else 1.055 * v ** (1 / 2.4) - .055
def lab(h):
    r, g, b = (_lin(int(h[i:i+2], 16) / 255) for i in (1, 3, 5))
    l, m, s = (x ** (1 / 3) for x in (.4122214708*r + .5363325363*g + .0514459929*b, .2119034982*r + .6806995451*g + .1073969566*b, .0883024619*r + .2817188376*g + .6299787005*b))
    return (.2104542553*l + .7936177850*m - .0040720468*s, 1.9779984951*l - 2.4285922050*m + .4505937099*s, .0259040371*l + .7827717662*m - .8086757660*s)
def hex_(c):
    L, a, b = c; l, m, s = ((L + x*a + y*b) ** 3 for x, y in ((.3963377774, .2158037573), (-.1055613458, -.0638541728), (-.0894841775, -1.2914855480)))
    return "#" + "".join(f"{round(_srgb(v)*255):02X}" for v in (4.0767416621*l - 3.3077115913*m + .2309699292*s, -1.2684380046*l + 2.6097574011*m - .3413193965*s, -.0041960863*l - .7034186147*m + 1.7076147010*s))
def smooth(hues, n=10):
    """색 몇 개를 지나는 매끈한 띠의 마디 n개. 양 끝 색은 그대로."""
    P = [lab(h) for h in hues]; P = [P[0]] + P + [P[-1]]; out = []
    for k in range(n):
        z = k / (n - 1) * (len(hues) - 1); i = min(int(z), len(hues) - 2); f = z - i; a, b, c, d = P[i:i+4]
        out.append(hex_([.5 * (2*q + (r - p)*f + (2*p - 5*q + 4*r - s)*f*f + (3*q - p - 3*r + s)*f**3) for p, q, r, s in zip(a, b, c, d)]))
    return tuple(out)
if __name__ == "__main__":
    assert all(hex_(lab(h)) == h for h in ("#35ADE0", "#7A5FF0", "#1F1F22", "#FFFFFF")); print(smooth(("#35ADE0", "#7A5FF0", "#E564B0", "#FF9F45")))
