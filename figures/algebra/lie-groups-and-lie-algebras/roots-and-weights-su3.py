"""Roots of SU(3) and the weights of the quark and antiquark triplets, in the orthonormal
coordinates (T3, T8) with T_a = lambda_a / 2.

The six roots (weights of the adjoint representation) form a regular hexagon of unit length; the
simple roots alpha1 = (1/2, sqrt3/2) and alpha2 = (1/2, -sqrt3/2) are drawn thick. The quark
weights u, d, s form a triangle and the antiquark weights the inverted triangle. Roots, lengths
and the 120 degree angle between the simple roots are computed and checked by the script.
Used by content/algebra/lie-groups-and-lie-algebras/roots-and-weights.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/lie-groups-and-lie-algebras/roots-and-weights-su3.py
"""
from math import acos, atan2, degrees, isclose, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320
CX, CY, S = 250, 160, 120    # pixel of the origin and pixels per unit
r3 = sqrt(3)
quarks = {"u": (0.5, 1 / (2 * r3)), "d": (-0.5, 1 / (2 * r3)), "s": (0.0, -1 / r3)}
anti = {f"{k}̄": (-x, -y) for k, (x, y) in quarks.items()}
roots = {}
for a in quarks:
    for b in quarks:
        if a != b:
            roots[a + b] = (quarks[a][0] - quarks[b][0], quarks[a][1] - quarks[b][1])
assert len(roots) == 6 and all(isclose(x * x + y * y, 1) for x, y in roots.values())
A1 = roots["us"]                                       # alpha1 = u - s = (1/2, sqrt3/2)
A2 = roots["ud"][0] - A1[0], roots["ud"][1] - A1[1]   # alpha1 + alpha2 = (1, 0) = u - d
assert isclose(A2[0], 0.5) and isclose(A2[1], -r3 / 2)
ANGLE = degrees(acos(A1[0] * A2[0] + A1[1] * A2[1]))
assert isclose(ANGLE, 120)


def px(x):
    return round(CX + x * S)


def py(y):
    return round(CY - y * S)


def arrow(x, y, color, width):
    """Arrow from the origin to (x, y), with a small filled head."""
    X, Y = px(x), py(y)
    L = sqrt((X - CX) ** 2 + (Y - CY) ** 2)
    ux, uy = (X - CX) / L, (Y - CY) / L
    bx, by = X - 11 * ux, Y - 11 * uy
    head = f"{X},{Y} {round(bx - 5 * uy)},{round(by + 5 * ux)} {round(bx + 5 * uy)},{round(by - 5 * ux)}"
    return (f'<path d="M{CX} {CY}L{round(bx)} {round(by)}" stroke="{color}" stroke-width="{width}"/>'
            f'<polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<path d="M{px(-1.3)} {CY}H{px(1.3)}M{CX} {py(1.15)}V{py(-1.15)}" stroke="{INK}" stroke-width="0.8" fill="none"/>')
hexagon = sorted(roots.values(), key=lambda v: atan2(v[1], v[0]))
pts = " ".join(f"{px(x)},{py(y)}" for x, y in hexagon)
out.append(f'<polygon points="{pts}" fill="none" stroke="{INK}" stroke-dasharray="2 4"/>')
for name, (x, y) in roots.items():
    simple = isclose(x, A1[0]) and isclose(y, A1[1]) or isclose(x, A2[0]) and isclose(y, A2[1])
    out.append(arrow(x, y, INK, 3 if simple else 1.2))
for tri, color, dash in ((quarks, RED, ""), (anti, BLUE, "7 4")):
    p = " ".join(f"{px(x)},{py(y)}" for x, y in tri.values())
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polygon points="{p}" fill="none" stroke="{color}" stroke-width="2"{style}/>')
for name, (x, y) in quarks.items():
    out.append(f'<circle cx="{px(x)}" cy="{py(y)}" r="6" fill="{RED}"/>')
    out.append(f'<text x="{px(x) + (10 if x >= 0 else -10)}" y="{py(y) + (16 if y < 0 else -8)}" fill="{RED}" '
               f'font-style="italic" text-anchor="{"start" if x >= 0 else "end"}">{name}</text>')
for name, (x, y) in anti.items():
    out.append(f'<rect x="{px(x) - 5}" y="{py(y) - 5}" width="10" height="10" fill="{BLUE}"/>')
    out.append(f'<text x="{px(x) + (10 if x >= 0 else -10)}" y="{py(y) + (16 if y < 0 else -8)}" fill="{BLUE}" '
               f'font-style="italic" text-anchor="{"start" if x >= 0 else "end"}">{name}</text>')
# labels of the simple roots, next to their tips
out.append(f'<text x="{px(A1[0]) + 8}" y="{py(A1[1]) - 4}">α₁</text>')
out.append(f'<text x="{px(A2[0]) + 8}" y="{py(A2[1]) + 14}">α₂</text>')
out.append(f'<text x="{px(1.3) + 6}" y="{CY + 4}" font-style="italic">T₃</text>')
out.append(f'<text x="{CX + 6}" y="{py(1.15) + 4}" font-style="italic">T₈</text>')
# ticks at +-1 on T3 and their labels
out.append(f'<path d="M{px(1)} {CY}v5M{px(-1)} {CY}v5" stroke="{INK}"/>')
out.append(f'<text x="{px(1) + 4}" y="{CY + 17}">1</text><text x="{px(-1) - 4}" y="{CY + 17}" text-anchor="end">−1</text>')
# legend
LX = 450
out.append(f'<path d="M{LX} 60h28" stroke="{INK}" stroke-width="3"/><text x="{LX + 36}" y="64">simple roots</text>')
out.append(f'<path d="M{LX} 84h28" stroke="{INK}" stroke-width="1.2"/><text x="{LX + 36}" y="88">other roots</text>')
out.append(f'<circle cx="{LX + 14}" cy="108" r="6" fill="{RED}"/><text x="{LX + 36}" y="112">quarks, 3</text>')
out.append(f'<rect x="{LX + 9}" y="127" width="10" height="10" fill="{BLUE}"/><text x="{LX + 36}" y="136">antiquarks, 3̄</text>')
out.append(f'<text x="{LX}" y="176">all roots have length 1</text>')
out.append(f'<text x="{LX}" y="194">angle α₁ to α₂: {ANGLE:.0f}°</text>')
out.append(f'<text x="{LX}" y="212">α₁ + α₂ = (1, 0) = <tspan font-style="italic">u</tspan> − <tspan font-style="italic">d</tspan></text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
