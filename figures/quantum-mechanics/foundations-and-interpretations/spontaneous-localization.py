"""Spontaneous localization in the GRW model and the present limits on the collapse rate.

Left: |psi|^2 of a particle in a superposition of two packets of unequal weight, before and after one
localization centred close to the right-hand packet, computed with the Gaussian factor of the model.
Right: proposed values and experimental upper limits for the rate per nucleon at r_C = 100 nm.
Limits: cantilever 2.0e-10 and bulk heating (CUORE) 3.3e-11 as quoted in arXiv:2203.04231; germanium
X-rays 4.9e-15 (Majorana Demonstrator, 95 % C.L.) from arXiv:2202.01343; LISA Pathfinder 8.3e-11 from arXiv:2411.17588; XENONnT 3.7e-17 (95 % C.L.) from
arXiv:2506.05507. Proposals: GRW 1e-16; Adler 4e-8 with an uncertainty of two powers of ten.
Used by content/quantum-mechanics/foundations-and-interpretations/objective-collapse-theories.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/foundations-and-interpretations/spontaneous-localization.py
"""
from math import exp, log10
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 330
X0, X1, YB = 44, 316, 270
A, S, WL = 3.0, 0.45, 0.4        # packet centres at -A and +A, width, weight of the left packet (unit r_C)
XL, YT2, YB2 = 420, 40, 290      # axis of the right plot
LO, HI = -18, -5


def before(x):
    left = WL ** 0.5 * exp(-(x + A) ** 2 / (4 * S * S))
    right = (1 - WL) ** 0.5 * exp(-(x - A) ** 2 / (4 * S * S))
    return left + right


def hit(x, a):
    return exp(-(x - a) ** 2 / 2)


def norm(f):
    return sum(f(i / 100) ** 2 for i in range(-600, 601)) / 100


def px(x):
    return X0 + (x + 5) / 10 * (X1 - X0)


def ly(v):
    return YB2 - (log10(v) - LO) / (HI - LO) * (YB2 - YT2)


CENTRE = 2.7
xs = [i / 20 - 5 for i in range(201)]
after = lambda x: before(x) * hit(x, CENTRE)
n0, n1 = norm(before), norm(after)
peak = max(after(x) ** 2 / n1 for x in xs)


def row(f, n, base, height=72):
    return " ".join(f"{px(x):.1f},{base - height * f(x) ** 2 / n / peak:.1f}" for x in xs)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">',
       '<g fill="none">']
B1, B2 = 138, YB
for base in (B1, B2):
    out.append(f'<path d="M{X0} {base}H{X1}" stroke="{INK}"/>')
    out.append('<path d="' + "".join(f"M{px(x):.1f} {base}v4" for x in range(-4, 5, 2)) + f'" stroke="{INK}"/>')
out.append(f'<polyline points="{row(before, n0, B1)}" stroke="{BLUE}" stroke-width="2"/>')
bell = " ".join(f"{px(x):.1f},{B1 - 72 * hit(x, CENTRE):.1f}" for x in xs if hit(x, CENTRE) > 0.004)
out.append(f'<polyline points="{bell}" stroke="{RED}" stroke-width="1.6" stroke-dasharray="6 3"/>')
out.append(f'<polyline points="{row(after, n1, B2)}" stroke="{BLUE}" stroke-width="2"/>')

# Right plot
out.append(f'<path d="M{XL} {YT2}V{YB2}" stroke="{INK}"/>')
out.append('<path d="' + "".join(f"M{XL} {ly(10.0 ** e):.1f}h-5" for e in range(LO, HI + 1)) + f'" stroke="{INK}"/>')
out.append("</g>")
LIMITS = [(2.0e-10, "cantilever", -5), (8.3e-11, "LISA Pathfinder", 2), (3.3e-11, "bulk heating, CUORE", 11),
          (4.9e-15, "X-rays, germanium", 4), (3.7e-17, "X-rays, XENONnT", 12)]
for v, name, dy in LIMITS:
    y = ly(v)
    out.append(f'<path d="M{XL} {y:.1f}h22m-6 0v9m-3 -4l3 4l3 -4" stroke="{BLUE}" fill="none" stroke-width="1.6"/>')
    out.append(f'<text x="{XL + 30}" y="{y + dy:.1f}" fill="{BLUE}" font-size="11">{name}</text>')
a1, a2, a = ly(4e-6), ly(4e-10), ly(4e-8)
XA = XL + 125
out.append(f'<path d="M{XA - 4} {a1:.1f}h8m-4 0V{a2:.1f}m-4 0h8" stroke="{RED}" fill="none" stroke-width="1.6"/>')
out.append(f'<circle cx="{XA}" cy="{a:.1f}" r="4.5" fill="{RED}"/>')
out.append(f'<text x="{XA + 12}" y="{a + 4:.1f}" fill="{RED}">Adler</text>')
g = ly(1e-16)
out.append(f'<circle cx="{XL}" cy="{g:.1f}" r="4.5" fill="#fff" stroke="{RED}" stroke-width="2"/>')
out.append(f'<text x="{XL + 30}" y="{g + 1:.1f}" fill="{RED}">GRW</text>')

out.append('<g text-anchor="middle">')
out.append(f'<text x="{(X0 + X1) / 2}" y="18">one localization</text>')
for x in range(-4, 5, 2):
    out.append(f'<text x="{px(x):.1f}" y="{YB + 18}">{str(x).replace("-", "−")}</text>')
out.append('</g>')
SUB = '<tspan font-size="9" dy="3">C</tspan>'
out.append(f'<text x="146" y="{YB + 38}">position x / r{SUB}</text>')
out.append(f'<text x="392" y="18">rate per nucleon (s⁻¹) at r{SUB}<tspan dy="-3"> = 100 nm</tspan></text>')
out.append(f'<text x="{XL + 30}" y="312" font-size="11">bars: upper limits; circles: proposals</text>')
out.append(f'<text x="{X0 + 4}" y="48">|ψ|² before (solid)</text>')
out.append(f'<text x="{X0 + 4}" y="66" fill="{RED}">hit factor (dashed)</text>')
out.append(f'<text x="{X0 + 4}" y="196">|ψ|² after</text>')
out.append('<g text-anchor="end" font-size="11">')
for e in range(LO, HI + 1, 2):
    sup = str(e).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
    out.append(f'<text x="{XL - 8}" y="{ly(10.0 ** e) + 4:.1f}">10{sup}</text>')
out.append("</g></svg>")

if __name__ == "__main__":
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
