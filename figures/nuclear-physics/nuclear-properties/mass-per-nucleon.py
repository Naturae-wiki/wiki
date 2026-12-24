"""Mass per nucleon of some neutral atoms, relative to the atomic mass unit.

Plots (m / A - 1 u) in thousandths of u (mu) against mass number A, using atomic masses
in u: 1H 1.00782503, 4He 4.00260325, 12C 12 (exact, by definition), 16O 15.99491462,
56Fe 55.93493700, 62Ni 61.92834500, 208Pb 207.97665210, 238U 238.05078820 (atomic mass
evaluation values, rounded). The dashed line at 8.66 mu is the free neutron; the free
hydrogen atom is the first point. The gap between the free particles and the bound atoms is
the mass defect per nucleon.
Used by content/nuclear-physics/nuclear-properties/nuclear-mass.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/nuclear-physics/nuclear-properties/mass-per-nucleon.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
ATOMS = [  # label, A, atomic mass in u, label dx, label dy
    ("hydrogen-1", 1, 1.00782503, 10, 4),
    ("helium-4", 4, 4.00260325, 10, -8),
    ("carbon-12", 12, 12.0, 8, -10),
    ("oxygen-16", 16, 15.99491462, 10, 4),
    ("iron-56", 56, 55.93493700, -10, 4),
    ("nickel-62", 62, 61.92834500, 8, -10),
    ("lead-208", 208, 207.97665210, -8, 18),
    ("uranium-238", 238, 238.05078820, -8, -12),
]
NEUTRON = 1.00866492
W, H = 640, 360
X0, X1, Y0, Y1 = 70, 610, 300, 30
A_HI, Y_LO, Y_HI = 250.0, -3.0, 10.0

gx = lambda a: X0 + (X1 - X0) * a / A_HI
gy = lambda v: Y0 - (Y0 - Y1) * (v - Y_LO) / (Y_HI - Y_LO)


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def seg(x0, y0, x1, y1, colour=INK, width=1.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{d}/>')


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif">']
parts += [seg(X0, Y0, X1 + 6, Y0), seg(X0, Y0, X0, Y1 - 6)]
for a in range(0, 251, 50):
    parts += [seg(gx(a), Y0, gx(a), Y0 + 4), text(gx(a), Y0 + 17, f"{a}", INK, 11)]
for v in range(-2, 11, 2):
    parts += [seg(X0 - 4, gy(v), X0, gy(v)), text(X0 - 8, gy(v) + 4, f"{v}".replace("-", "\u2212"), INK, 11, "end")]
parts += [text((X0 + X1) / 2, Y0 + 38, "mass number A", INK, 12),
          text(X0 - 40, (Y0 + Y1) / 2, "m / A \u2212 1 u (thousandths of u)", INK, 12, "middle",
               f' transform="rotate(-90 {X0 - 40} {(Y0 + Y1) / 2})"')]
parts.append(seg(X0, gy(0), X1, gy(0), INK, 1, "2 3"))
parts.append(text(gx(125), gy(0) - 6, "1 u per nucleon (carbon-12)", INK, 11, "middle"))
vn = (NEUTRON - 1) * 1000
parts.append(seg(X0, gy(vn), X1, gy(vn), BLUE, 1.6, "7 4"))
parts.append(text(X1 - 4, gy(vn) - 6, f"free neutron, {vn:.2f}", BLUE, 12, "end"))
pts = []
for label, a, m, dx, dy in ATOMS:
    v = (m / a - 1) * 1000
    pts.append((gx(a), gy(v)))
    anchor = "start" if dx > 0 else ("end" if dx < 0 else "middle")
    num = f"{v:.2f}".replace("-", "\u2212")
    parts.append(text(gx(a) + dx, gy(v) + dy, f"{label}, {num}", RED, 11, anchor))
for x, y in pts:
    parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{RED}"/>')
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
