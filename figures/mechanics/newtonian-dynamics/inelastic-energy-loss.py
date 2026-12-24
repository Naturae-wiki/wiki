"""Fraction of the kinetic energy lost when a body hits another at rest, against the mass ratio.

The fraction is (1 - e^2) m2 / (m1 + m2), with e the coefficient of restitution; e = 0 is the
perfectly inelastic collision. The mass ratio is on a logarithmic scale.
Used by content/mechanics/newtonian-dynamics/inelastic-collisions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/inelastic-energy-loss.py
"""
from math import log
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def line(d, color=INK, w=1.5, dash="", fill="none"):
    """SVG path."""
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"{style}/>')


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def poly(points):
    """Path through a list of pixel points."""
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)

X0, X1, Y0, Y1 = 70, 640, 262, 24
LO, HI = -2.0, 3.0                      # decades of the mass ratio m2/m1


def px(ratio):
    return X0 + (log(ratio) / log(10) - LO) / (HI - LO) * (X1 - X0)


def py(f):
    return Y0 - f * (Y0 - Y1)


def lost(ratio, e=0.0):
    """Fraction of the kinetic energy lost, target at rest."""
    return (1 - e * e) * ratio / (1 + ratio)


for f in (0, 0.25, 0.5, 0.75, 1):
    line(f"M{X0} {py(f):.1f}H{X1}", INK, 0.3)
    text(X0 - 8, py(f) + 4, f"{100 * f:.0f}%", INK, "end")
line(f"M{X0} {Y1}V{Y0}H{X1}")
for k, name in zip(range(-2, 4), ("0.01", "0.1", "1", "10", "100", "1000")):
    line(f"M{px(10 ** k):.1f} {Y0}v5")
    text(px(10 ** k), Y0 + 19, name, INK, "middle")
text((X0 + X1) / 2, Y0 + 42, f"target mass / projectile mass, {it('m')}₂/{it('m')}₁", INK, "middle")
text(0, 0, "kinetic energy lost", INK, "middle", f' transform="translate(16 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
ratios = [10 ** (LO + i * (HI - LO) / 60) for i in range(61)]
line(poly([(px(r), py(lost(r))) for r in ratios]), RED, 2.5)
line(poly([(px(r), py(lost(r, 0.7))) for r in ratios]), BLUE, 2, "7 4")
for r, name, dx, dy, anchor in ((0.01, "hammer on a nail", 6, -32, "start"),
                                (1.5, "moving car, parked car", -12, -4, "end"),
                                (200, "bullet in a block", 0, 22, "middle")):
    out.append(f'<circle cx="{px(r):.1f}" cy="{py(lost(r)):.1f}" r="5" fill="{RED}"/>')
    text(px(r) + dx, py(lost(r)) + dy, name, INK, anchor)
text(px(3.2), py(0.66), "bodies stick together", RED)
text(px(30), py(0.41), "bounce with e = 0.7", BLUE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
