"""The triple S, L2, S' as nested sets and as decay of Hermite coefficients.

Left: the three nested spaces with sample elements. Right: |c_n| for even n, log scale, where
c_n is the pairing with the normalized Hermite function h_n, for exp(-x^2) (in S), the box
|x| < 1 (in L2 only) and delta(x) (in S' only).
Used by content/analysis/distributions-and-function-spaces/rigged-hilbert-spaces.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/distributions-and-function-spaces/gelfand-triple-hermite-coefficients.py
"""
from math import exp, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none", opacity=""):
    """Stroked path; dash and opacity are optional."""
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    opacity = f' fill-opacity="{opacity}"' if opacity else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dash}{opacity}/>')


def poly(points):
    """Pixel points -> path data."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)


def frange(a, b, n):
    return [a + (b - a) * i / n for i in range(n + 1)]


def num(v):
    """Number as a label, with a real minus sign."""
    return f"{v:g}".replace("-", "−")


N = 60


def hermite(x):
    """h_0(x), ..., h_N(x) by the stable three-term recurrence."""
    h = [pi ** -0.25 * exp(-x * x / 2)]
    h.append(sqrt(2) * x * h[0])
    for n in range(1, N):
        h.append(sqrt(2 / (n + 1)) * x * h[n] - sqrt(n / (n + 1)) * h[n - 1])
    return h


def coefficients(f, a, steps):
    """Integrals of f * h_n over (-a, a), f even: Simpson's rule on (0, a), doubled."""
    s = a / steps
    c = [0.0] * (N + 1)
    for i in range(steps + 1):
        w = (1 if i in (0, steps) else 4 if i % 2 else 2) * s / 3 * 2 * f(i * s)
        for n, h in enumerate(hermite(i * s)):
            c[n] += w * h
    return c


# --- Left: nested spaces ---
for cx, rxx, ryy, color, op, dash in ((160, 150, 122, RED, "0.10", "7 4"), (160, 108, 82, BLUE, "0.14", ""),
                                      (160, 66, 42, GREEN, "0.25", "2 3")):
    out.append(f'<ellipse cx="{cx}" cy="{160 + (122 - ryy) * 0.55:.1f}" rx="{rxx}" ry="{ryy}" fill="{color}" '
               f'fill-opacity="{op}" stroke="{color}" stroke-width="2"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
text(160, 62, "Φ′ = S′", "middle", RED, ' font-size="14"')
text(160, 82, "δ(x), plane waves, 1", "middle")
text(160, 122, "H = L²", "middle", BLUE, ' font-size="14"')
text(160, 142, "box function", "middle")
text(160, 198, "Φ = S", "middle", GREEN, ' font-size="14"')
text(160, 218, "Gaussians", "middle")
text(160, 20, "the three spaces")


# --- Right: decay of the coefficients ---
def px(n):
    return 400 + 4 * n


def py(c):
    return 50 - 48 * log10(c)


path(f"M{px(0)} 35V242H{px(61)}")
for n in range(0, 61, 20):
    path(f"M{px(n)} 242v4")
    text(px(n), 259, str(n))
for e, label in enumerate(("1", "10⁻¹", "10⁻²", "10⁻³", "10⁻⁴")):
    path(f"M{px(0)} {py(10.0 ** -e):.1f}h-4")
    text(px(0) - 8, py(10.0 ** -e) + 4, label, "end")
series = ((hermite(0.0), RED, "circle"), (coefficients(lambda x: 1.0, 1.0, 400), BLUE, "square"),
          (coefficients(lambda x: exp(-x * x), 8.0, 1600), GREEN, "triangle"))
for c, color, kind in series:
    pts = [(px(n), py(abs(c[n]))) for n in range(0, N + 1, 2) if abs(c[n]) > 1e-4]
    if kind == "circle":
        out += [f'<circle cx="{x}" cy="{y:.1f}" r="3" fill="{color}"/>' for x, y in pts]
    elif kind == "square":
        out += [f'<rect x="{x - 2.7:.1f}" y="{y - 2.7:.1f}" width="5.4" height="5.4" fill="{color}"/>' for x, y in pts]
    else:
        out += [f'<path d="M{x} {y - 4:.1f}l4 7h-8z" fill="{color}"/>' for x, y in pts]
text(px(26), 58, f"{it('δ')}({it('x')}): too slow for {it('L')}²", "start", RED)
text(px(16), 163, f"box: in {it('L')}², not in {it('S')}", "start", BLUE)
text(px(17), 215, f"exp(−{it('x')}²): in {it('S')}", "start", GREEN)
text(px(30), 284, "index n of the Hermite function")
text(px(30), 20, "size of the Hermite coefficients")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
