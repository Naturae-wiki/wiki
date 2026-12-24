"""Pure and mixed states of a two-state system.

Left: the x-z section of the Bloch ball. The mixture rho = 3/4 |0><0| + 1/4 |+><+| lies on the
chord joining the two pure states, and also on the diameter through its own eigenstates.
Right: probability of the outcome "along n" when the measurement axis n is turned by theta from
z towards x, P = (1 + r.n)/2, for the pure state |+>, for rho and for the maximally mixed state.
Used by content/quantum-mechanics/open-systems/density-matrix.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/open-systems/bloch-disc-and-mixtures.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 320
CX, CY, R = 158, 162, 112          # left: centre and radius of the disc
X0, X1, Y0, Y1 = 390, 660, 262, 40  # right: plot area
RHO = (0.25, 0.75)                 # Bloch vector (x, z) of the mixture


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", fill=INK, bg=0):
    """Label at (x, y); bg is the width of a white box drawn behind it."""
    box = ""
    if bg:
        left = {"start": x, "middle": x - bg / 2, "end": x - bg}[anchor]
        box = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{bg + 4}" height="15" fill="#fff"/>'
    return f'{box}<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}">{s}</text>'


def path(points, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def bx(x, z):
    """Bloch coordinates -> pixels."""
    return CX + R * x, CY - R * z


def prob(r, deg):
    """Probability of the outcome along the axis at angle deg from z towards x."""
    a = deg * pi / 180
    return (1 + r[0] * sin(a) + r[1] * cos(a)) / 2


def plot(deg, p):
    """Right plot: angle and probability -> pixels."""
    return X0 + deg / 360 * (X1 - X0), Y0 - p * (Y0 - Y1)


# --- Left: Bloch disc ---
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="#f4f1ea" stroke="{INK}" stroke-width="2"/>')
out.append(f'<path d="M{CX - R - 14} {CY}H{CX + R + 20}M{CX} {CY + R + 14}V{CY - R - 20}" '
           f'stroke="{INK}" stroke-width="0.8"/>')
length = hypot(*RHO)
ex, ez = RHO[0] / length, RHO[1] / length
out.append(path([bx(0, 1), bx(1, 0)], RED, "", 2))
out.append(path([bx(ex, ez), bx(-ex, -ez)], BLUE, "6 4", 2))
for p, color in ((bx(0, 1), RED), (bx(1, 0), RED), (bx(ex, ez), BLUE), (bx(-ex, -ez), BLUE)):
    out.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4.5" fill="#fff" stroke="{color}" '
               f'stroke-width="2"/>')
px, py = bx(*RHO)
out.append(f'<rect x="{px - 5:.1f}" y="{py - 5:.1f}" width="10" height="10" fill="{INK}"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="4.5" fill="{GREEN}"/>')
out.append(text(CX - 8, CY - R - 8, "|0&gt;", "end"))
out.append(text(CX - 8, CY + R + 18, "|1&gt;", "end"))
out.append(text(CX + R + 8, CY + 18, "|+&gt;"))
out.append(text(CX - R - 8, CY + 18, "|−&gt;", "end"))
out.append(text(CX + 6, CY - R - 14, it("z")))
out.append(text(CX + R + 24, CY + 4, it("x")))
out.append(text(px + 11, py + 3, it("ρ")))
out.append(text(CX - 9, CY - 9, "1/2", "end", GREEN))
ax, ay = bx(ex, ez)
out.append(text(ax + 9, ay - 3, "eigenstate, 0.895", fill=BLUE))
bx_, by_ = bx(-ex, -ez)
out.append(text(bx_ - 6, by_ + 17, "eigenstate, 0.105", "end", BLUE))
out.append(text(CX, H - 8, "rim: pure states; inside: mixed states", "middle"))

# --- Right: outcome probabilities ---
out.append(f'<path d="M{X0} {Y1 - 8}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
ticks = "".join(f"M{plot(d, 0)[0]:.1f} {Y0}v4" for d in range(0, 361, 90))
ticks += "".join(f"M{X0} {plot(0, p)[1]:.1f}h-4" for p in (0, 0.5, 1))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
for d in range(0, 361, 90):
    out.append(text(plot(d, 0)[0], Y0 + 17, f"{d}°", "middle"))
for p in (0, 0.5, 1):
    out.append(text(X0 - 8, plot(0, p)[1] + 4, f"{p:g}", "end"))
for r, color, dash in (((0, 0), GREEN, "2 4"), ((1, 0), RED, ""), (RHO, BLUE, "7 4")):
    out.append(path([plot(d, prob(r, d)) for d in range(0, 361, 5)], color, dash))
out.append(text((X0 + X1) / 2, Y0 + 38, "axis angle θ from z towards x",
                "middle"))
out.append(f'<text transform="translate({X0 - 36} {(Y0 + Y1) / 2:.0f}) rotate(-90)" '
           f'text-anchor="middle">probability of the outcome +1</text>')
for i, (label, color, dash) in enumerate((("pure |+&gt;", RED, ""), (f"mixture {it('ρ')}", BLUE, "7 4"),
                                          ("1/2", GREEN, "2 4"))):
    x = X0 + 18 + 98 * i
    out.append(path([(x, 14), (x + 26, 14)], color, dash))
    out.append(text(x + 31, 18, label))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
