"""The Born rule as a rule relating two sets of probabilities.

A qubit with Bloch vector at angle theta from z. Left: the two experiments that are compared, one that
measures z directly and one that first performs a tetrahedral reference measurement. Right: the
probability of the result + along z. If the reference measurement is really performed, the law of total
probability holds and gives (1 + cos(theta)/3)/2; without it the Born rule gives (1 + cos(theta))/2.
Both curves are computed from the reference probabilities.
Used by content/quantum-mechanics/foundations-and-interpretations/qbism.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/foundations-and-interpretations/qbism-born-rule-weights.py
"""
from math import cos, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 300
X0, X1, YT, YB = 390, 640, 34, 246
TETRA = [(0, 0, 1)] + [(2 * sqrt(2) / 3 * cos(a), 2 * sqrt(2) / 3 * sin(a), -1 / 3)
                       for a in (0, 2 * pi / 3, 4 * pi / 3)]


def reference(theta):
    """Probabilities of the four reference results."""
    r = (sin(theta), 0, cos(theta))
    return [(1 + sum(a * b for a, b in zip(r, n))) / 4 for n in TETRA]


COND = [(1 + n[2]) / 2 for n in TETRA]      # probability of + along z after each reference result


def total(theta):
    return sum(p * c for p, c in zip(reference(theta), COND))


def born(theta):
    return sum((3 * p - 0.5) * c for p, c in zip(reference(theta), COND))


def px(deg):
    return X0 + deg / 180 * (X1 - X0)


def py(q):
    return YB - q * (YB - YT)


def box(x, y, w, h, *lines):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="none" stroke="{INK}"/>'
    first = y + h / 2 + 4 - 7.5 * (len(lines) - 1)
    return s + "".join(f'<text x="{x + w / 2}" y="{first + 15 * i:.1f}" text-anchor="middle">{t}</text>'
                       for i, t in enumerate(lines))


def arrow(x1, x2, y, colour, dash=""):
    return (f'<path d="M{x1} {y}H{x2 - 7}" stroke="{colour}" stroke-width="2" fill="none"{dash}/>'
            f'<path d="M{x2} {y}l-8 -4v8z" fill="{colour}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']
DASH = ' stroke-dasharray="7 4"'
out.append(f'<text x="8" y="46" fill="{BLUE}">A: only z is measured</text>')
out.append(box(8, 58, 56, 40, "qubit") + arrow(64, 254, 78, BLUE) + box(254, 58, 66, 40, "z: + or −"))
out.append(f'<text x="8" y="146" fill="{RED}">B: reference measurement first</text>')
out.append(box(8, 158, 56, 40, "qubit") + arrow(64, 100, 178, RED, DASH) + box(100, 158, 104, 40, "4 results", "i = 1, 2, 3, 4")
           + arrow(204, 254, 178, RED, DASH) + box(254, 158, 66, 40, "z: + or −"))
out.append('<text x="82" y="216" text-anchor="middle">p(i)</text><text x="229" y="216" text-anchor="middle">r(+|i)</text>')
out.append(f'<text x="8" y="252" fill="{BLUE}">A: q(+) = Σ (3p(i) − 1/2) r(+|i)</text>')
out.append(f'<text x="8" y="274" fill="{RED}">B: Σ p(i) r(+|i)</text>')

out.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {YT}V{YB}H{X1}"/><path d="'
           + "".join(f"M{px(d):.1f} {YB}v4" for d in range(0, 181, 60))
           + "".join(f"M{X0} {py(q / 4):.1f}h-4" for q in range(5)) + '"/>')
for f, colour, dash in ((born, BLUE, ""), (total, RED, DASH)):
    pts = " ".join(f"{px(d):.1f},{py(f(radians(d))):.1f}" for d in range(0, 181, 5))
    out.append(f'<polyline points="{pts}" stroke="{colour}" stroke-width="2"{dash}/>')
out.append("</g>")
out.append(f'<circle cx="{px(0)}" cy="{py(born(0)):.1f}" r="4.5" fill="{BLUE}"/>')
out.append(f'<rect x="{px(0) - 4}" y="{py(total(0)) - 4:.1f}" width="8" height="8" fill="{RED}"/>')
out.append(f'<text x="{px(50):.0f}" y="{py(0.93):.0f}" fill="{BLUE}">A (solid)</text>')
out.append(f'<text x="{px(104):.0f}" y="{py(0.53):.0f}" fill="{RED}">B (dashed)</text>')
out.append('<g text-anchor="middle">')
for d in range(0, 181, 60):
    out.append(f'<text x="{px(d):.1f}" y="{YB + 17}">{d}°</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{YB + 38}">angle θ of the state from z</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="18">probability of + along z</text></g>')
out.append('<g text-anchor="end">')
for q in range(5):
    out.append(f'<text x="{X0 - 8}" y="{py(q / 4) + 4:.1f}">{q / 4:g}</text>')
out.append("</g></svg>")

if __name__ == "__main__":
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
