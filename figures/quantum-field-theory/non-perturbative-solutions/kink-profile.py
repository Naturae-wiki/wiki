"""The kink of the double-well scalar field theory in one space dimension.

Left: the potential V(phi) = (lambda / 4) (phi^2 - v^2)^2 in units of its barrier height
lambda v^4 / 4, with its two minima (the two vacua) at phi = -v and phi = +v. Right: the static
kink phi(x) = v tanh(m x / 2), which joins the two vacua, and its energy density
(m^4 / 8 lambda) sech^4(m x / 2) in units of its peak value; the script also integrates the
energy density numerically and checks the total against M = m^3 / (3 lambda).
Used by content/quantum-field-theory/non-perturbative-solutions/solitons.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/non-perturbative-solutions/kink-profile.py
"""
from math import cosh, tanh
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
LX0, LX1 = 50, 270           # left panel: pixel columns of phi/v = -1.5 and +1.5
LY0, LY1 = 240, 40           # left panel: pixel rows of V = 0 and V = 1.6 barrier heights
RX0, RX1 = 370, 640          # right panel: pixel columns of m x = -6 and +6
RYM, RS = 140, 90            # right panel: pixel row of phi = 0, pixels per unit of phi/v


def potential(f):
    """V in units of the barrier height, as a function of f = phi / v."""
    return (f * f - 1) ** 2


def kink(s):
    """phi / v as a function of s = m x."""
    return tanh(s / 2)


def density(s):
    """Energy density in units of its peak value m^4 / (8 lambda)."""
    return 1 / cosh(s / 2) ** 4


# Check: the integral of the density over s is 8/3, so M = (m^4 / 8 lambda)(8 / 3m) = m^3 / 3 lambda.
h = 0.001
integral = sum(density(-40 + (i + 0.5) * h) for i in range(80000)) * h
assert abs(integral - 8 / 3) < 1e-6


def fx(f):
    return round(LX0 + (f + 1.5) / 3 * (LX1 - LX0))


def vy(u):
    return round(LY0 - u / 1.6 * (LY0 - LY1))


def sx(s):
    return round(RX0 + (s + 6) / 12 * (RX1 - RX0))


def py(f):
    return round(RYM - RS * f)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       f'<g fill="none" stroke="{INK}">']

# --- Left: double-well potential ---
out.append(f'<path d="M{LX0} {LY0}H{LX1}M{fx(0)} {LY0}V{LY1 - 8}" stroke-width="0.6"/>')
out.append(f'<path d="' + "".join(f"M{fx(f)} {LY0}v4" for f in (-1, 0, 1)) + '"/>')
f_edge = 1.5
pot = " ".join(f"{fx(f)},{vy(potential(f))}" for f in (-f_edge + i * f_edge / 18 for i in range(37)))
out.append(f'<polyline points="{pot}" stroke-width="2"/>')
# barrier height marker
out.append(f'<path d="M{fx(0) - 14} {vy(1)}h28" stroke="{OCHRE}" stroke-dasharray="3 2"/>')

# --- Right: kink and energy density ---
out.append(f'<path d="M{RX0} {RYM}H{RX1}M{sx(0)} {py(-1.25)}V{py(1.25)}" stroke-width="0.6"/>')
out.append(f'<path d="M{RX0} {py(1)}H{RX1}M{RX0} {py(-1)}H{RX1}" stroke-dasharray="2 4"/>')
out.append(f'<path d="' + "".join(f"M{sx(s)} {RYM}v4" for s in range(-6, 7, 2)) + '"/>')
kpts = " ".join(f"{sx(i / 3)},{py(kink(i / 3))}" for i in range(-18, 19))
out.append(f'<polyline points="{kpts}" stroke="{BLUE}" stroke-width="2"/>')
dpts = " ".join(f"{sx(i / 3)},{py(density(i / 3))}" for i in range(-18, 19))
out.append(f'<polyline points="{dpts}" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>')
out.append("</g>")
# the two vacua: circle and square, on both panels
out.append(f'<circle cx="{fx(-1)}" cy="{vy(0)}" r="5" fill="{GREEN}"/>')
out.append(f'<rect x="{fx(1) - 5}" y="{vy(0) - 5}" width="10" height="10" fill="{GREEN}"/>')
out.append(f'<circle cx="{RX0 + 6}" cy="{py(-1)}" r="5" fill="{GREEN}"/>')
out.append(f'<rect x="{RX1 - 11}" y="{py(1) - 5}" width="10" height="10" fill="{GREEN}"/>')

# --- Text (no italics inside centred text) ---
out.append('<g text-anchor="middle">')
out.append(f'<text x="{(LX0 + LX1) // 2}" y="18">potential V(φ), two vacua</text>')
out.append(f'<text x="{fx(-1)}" y="{LY0 + 19}">−v</text>')
out.append(f'<text x="{fx(0)}" y="{LY0 + 19}">0</text>')
out.append(f'<text x="{fx(1)}" y="{LY0 + 19}">+v</text>')
out.append(f'<text x="{(LX0 + LX1) // 2}" y="{LY0 + 40}">field value φ</text>')
out.append(f'<text x="{(RX0 + RX1) // 2}" y="18">the kink joins the two vacua</text>')
out.append(f'<text x="{(RX0 + RX1) // 2}" y="{LY0 + 40}">position m x</text>')
for s in range(-6, 7, 2):
    if s:
        out.append(f'<text x="{sx(s)}" y="{RYM + 17}" font-size="10">{str(s).replace("-", "−")}</text>')
out.append("</g>")
out.append(f'<text x="{fx(0) + 18}" y="{vy(1) + 4}" fill="{OCHRE}" font-size="11">{it("λv")}⁴/4</text>')
out.append(f'<text x="{RX0 + 14}" y="{py(-1) - 8}" fill="{GREEN}" font-size="11">{it("φ")} = −{it("v")}</text>')
out.append(f'<text x="{RX1 - 60}" y="{py(1) - 9}" fill="{GREEN}" font-size="11">{it("φ")} = +{it("v")}</text>')
out.append(f'<text x="{sx(1.6)}" y="{py(0.45)}" fill="{BLUE}" font-size="11">{it("φ")} = {it("v")} tanh({it("mx")}/2)</text>')
out.append(f'<text x="{sx(-5.9)}" y="{py(0.45)}" fill="{RED}" font-size="11">energy density</text>')
out.append(f'<text x="{sx(-5.9)}" y="{py(0.45) + 14}" fill="{RED}" font-size="11">÷ its peak value</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
