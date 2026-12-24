"""Where the magnetic energy of a coaxial cable sits.

Left: cross-section of the cable; the current comes out of the page in the solid inner wire
(radius a) and returns in a thin shell of radius b = 5a. Each ring is shaded in proportion to
the energy density B^2/(2 mu0) on it, relative to the largest value, at r = a.
Right: energy per unit length contained within the radius r, as a fraction of the total:
(r/a)^4 / 4 inside the wire and 1/4 + ln(r/a) outside, in units of mu0 I^2 / (4 pi).
Used by content/electromagnetism/induction/magnetic-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/induction/coaxial-cable-magnetic-energy.py
"""
from math import exp, log
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 320
BA = 5.0                    # b / a
CX, CY, A = 158, 150, 26    # centre of the cable and radius of the inner wire, pixels


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def field(r):
    """B in units of its value at the surface of the wire; r in units of a."""
    return r if r < 1 else 1 / r


def energy(r):
    """Energy per unit length within r, in units of mu0 I^2/(4 pi)."""
    return r ** 4 / 4 if r < 1 else 0.25 + log(r)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: rings shaded by B^2 ---
edges = [i / 6 for i in range(7)] + [1 + i / 10 for i in range(1, 11)] + [2 + i / 5 for i in range(1, 16)]
for r0, r1 in zip(edges, edges[1:]):
    mid = (r0 + r1) / 2
    out.append(f'<circle cx="{CX}" cy="{CY}" r="{mid * A:.2f}" fill="none" stroke="{BLUE}" '
               f'stroke-width="{(r1 - r0) * A + 0.3:.2f}" stroke-opacity="{0.85 * field(mid) ** 2:.3f}"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="{A}" fill="none" stroke="{RED}" stroke-width="2"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="{BA * A}" fill="none" stroke="{RED}" stroke-width="4"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="3" fill="{RED}"/>')
# One field line with its direction (counterclockwise: the inner current comes out of the page).
rl = 3 * A
out.append(f'<circle cx="{CX}" cy="{CY}" r="{rl}" fill="none" stroke="{INK}" stroke-width="1.4"/>')
out.append(f'<path d="M{CX - rl} {CY + 7}l-5 -11h10z M{CX + rl} {CY - 7}l-5 11h10z" fill="{INK}"/>')
out.append(text(CX, CY - rl - 8, "field line of B"))
out.append(text(CX, CY + A + 17, "wire, radius a", RED))
out.append(text(CX, CY + BA * A + 26, "return shell, radius b = 5a", RED))

# --- Right: energy within r ---
X0, X1, YB, YT = 392, 644, 262, 20
total = energy(BA)


def px(r):
    return X0 + r / BA * (X1 - X0)


def py(f):
    return YB - f * (YB - YT)


out.append(f'<rect x="{X0}" y="{YT}" width="{px(1) - X0:.1f}" height="{YB - YT}" fill="{RED}" fill-opacity="0.13"/>')
out.append(text(px(0.5), YT + 18, "wire", RED))
out.append(f'<path d="M{X0} {YT}V{YB}H{X1}' + "".join(f"M{px(r):.1f} {YB}v4" for r in range(6))
           + "".join(f"M{X0} {py(k / 4):.1f}h-4" for k in range(5)) + f'" fill="none" stroke="{INK}"/>')
half = exp(total / 2 - 0.25)
out.append(f'<path d="M{X0} {py(0.5):.1f}H{px(half):.1f}" fill="none" stroke="{INK}" stroke-dasharray="3 4"/>')
pts = " ".join(f"{px(i / 20):.1f},{py(energy(i / 20) / total):.1f}" for i in range(101))
out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
f1 = energy(1) / total
out.append(f'<circle cx="{px(1):.1f}" cy="{py(f1):.1f}" r="4.5" fill="{RED}"/>')
out.append(text(px(1) + 12, py(f1) + 10, f"{100 * f1:.0f}% inside the wire", RED, "start"))
out.append(f'<circle cx="{px(half):.1f}" cy="{py(0.5):.1f}" r="4.5" fill="{BLUE}"/>')
out.append(text(px(half) + 12, py(0.5) + 10, f"half within {half:.2f} a", BLUE, "start"))
for r in range(6):
    out.append(text(px(r), YB + 18, str(r)))
for k in range(5):
    out.append(text(X0 - 8, py(k / 4) + 4.5, f"{k / 4:g}", anchor="end"))
out.append(text((X0 + X1) / 2, YB + 40, "distance from the axis, r / a"))
out.append(f'<text transform="translate(344 {(YB + YT) / 2}) rotate(-90)" text-anchor="middle">'
           'fraction of the energy within r</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
