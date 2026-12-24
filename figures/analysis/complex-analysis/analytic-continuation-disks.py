"""Analytic continuation of the geometric series by re-expansion.

The series sum z^n converges in |z| < 1 and equals 1/(1 - z). About a centre c its Taylor
coefficients are 1/(1 - c)^(n+1), so the radius of convergence is |1 - c|, the distance to the
singularity at z = 1. The script computes each radius from the coefficients (ratio test at
n = 400) for the centres 0, -1 and 2i and draws the three disks.
Used by content/analysis/complex-analysis/analytic-continuation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/analysis/complex-analysis/analytic-continuation-disks.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330
CX, CY, S = 240, 210, 46            # pixel position of z = 0 and pixels per unit


def coeff(c, n):
    """Taylor coefficient of 1/(1 - z) about c."""
    return 1 / (1 - c) ** (n + 1)


def radius(c, n=400):
    """Ratio-test value |a_n / a_(n+1)| of the radius of convergence of the series about c."""
    return abs(coeff(c, n) / coeff(c, n + 1))


DISKS = [  # centre, colour, dash, label
    (0, GREEN, "", "original series, centre 0"),
    (-1, BLUE, "7 4", "re-expansion about −1"),
    (2j, OCHRE, "2 4", "re-expansion about 2i"),
]


def px(z):
    return round(CX + z.real * S), round(CY - z.imag * S)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<path d="M{CX - 190} {CY}H{CX + 150}M{CX} {CY + 108}V{CY - 205}" stroke="{INK}" stroke-width="0.7"/>')
for k in (-3, -2, -1, 1, 2):
    x = CX + k * S
    out.append(f'<path d="M{x} {CY - 3}v6" stroke="{INK}"/>')
    out.append(f'<text x="{x}" y="{CY + 17}" text-anchor="middle">{str(k).replace("-", "−")}</text>')
for k in (1, 2, 3):
    y = CY - k * S
    out.append(f'<path d="M{CX - 3} {y}h6" stroke="{INK}"/>')
    out.append(f'<text x="{CX + 8}" y="{y + 4}">{k}i</text>')
radii = []
for c, col, dash, _ in DISKS:
    r = radius(complex(c))
    radii.append(r)
    x, y = px(complex(c))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{x}" cy="{y}" r="{round(r * S)}" fill="{col}" fill-opacity="0.07" '
               f'stroke="{col}" stroke-width="2"{d}/>')
    out.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="{col}"/>')
# The singularity.
x, y = px(1)
out.append(f'<path d="M{x - 6} {y - 6}l12 12M{x - 6} {y + 6}l12 -12" stroke="{RED}" stroke-width="2.5"/>')
out.append(f'<text x="{x + 8}" y="{y - 8}" fill="{RED}">singularity</text>')
# The point z = -2 evaluated in the text.
x, y = px(-2)
out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="none" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<text x="{x - 6}" y="{y - 10}" text-anchor="end">1/3</text>')

x0, y0 = 440, 40
out.append(f'<text x="{x0}" y="{y0}" font-weight="bold">1/(1 − {it("z")}) = Σ {it("z")}ⁿ</text>')
for i, ((c, col, dash, label), r) in enumerate(zip(DISKS, radii)):
    y = y0 + 34 + 44 * i
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x0} {y - 4}h28" stroke="{col}" stroke-width="2"{d}/>')
    out.append(f'<text x="{x0 + 36}" y="{y}">{label}</text>')
    out.append(f'<text x="{x0 + 36}" y="{y + 17}">radius {r:.3f}</text>')
yy = y0 + 34 + 44 * 3
out.append(f'<text x="{x0}" y="{yy}" font-size="11">each radius = distance to {it("z")} = 1</text>')
out.append(f'<text x="{x0}" y="{yy + 18}" font-size="11">○ at {it("z")} = −2: new series → 1/3</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print([round(r, 4) for r in radii])
