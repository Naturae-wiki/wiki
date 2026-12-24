"""Emission of light from a body, and the fraction of the mass given off in various processes.

Left: Einstein's 1905 situation. A body at rest emits two equal and opposite pulses of light of
energy L/2 each; in a frame in which the body moves at v the pulses have unequal energies, with
sum gamma*L (here v = 0.5 c, pulses along the motion). Right: the fraction Delta m / m =
(energy released) / (m c^2) for six processes, computed from the energies below, on a log scale.
Used by content/relativity/special-relativity/mass-energy-equivalence.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/special-relativity/rest-energy-released.py
"""
from math import log10, sqrt
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 336
C = 299792458.0
BETA = 0.5
U_H1, U_N, U_D, U_HE4 = 1.007825, 1.008665, 2.014102, 4.002603     # atomic masses, u
PROCESSES = [
    ("water cooling by 80 K", 4186 * 80 / C**2),                    # J per kg over c^2
    ("carbon burning", 393.5e3 / C**2 / 0.0440),                    # J/mol over kg/mol of CO2
    ("H atom forming", 13.606 / 938.783e6),                         # eV over eV
    ("p + n to deuteron", (U_H1 + U_N - U_D) / (U_H1 + U_N)),
    ("4 H to helium", (4 * U_H1 - U_HE4) / (4 * U_H1)),
    ("annihilation", 1.0),
]


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def arrow(x0, x1, y, color, width):
    s = 1 if x1 > x0 else -1
    return (f'<path d="M{x0:.1f} {y:.1f}H{x1 - 9 * s:.1f}" stroke="{color}" stroke-width="{width:.1f}"/>'
            f'<polygon points="{x1:.1f},{y:.1f} {x1 - 12 * s:.1f},{y - 7:.1f} {x1 - 12 * s:.1f},{y + 7:.1f}" '
            f'fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
g = 1 / sqrt(1 - BETA**2)
back, forth = g * (1 - BETA) / 2, g * (1 + BETA) / 2                 # pulse energies over L
XC = 134
for y, el, er, title, lab in (
        (86, .5, .5, "Body at rest", ("L/2", "L/2")),
        (216, back, forth, "Same body, moving at 0.5 c", (f"{back:.2f} L", f"{forth:.2f} L"))):
    out.append(text(XC, y - 50, title))
    out.append(arrow(XC - 26, XC - 26 - 90, y, OCHRE, 7 * el + 1))
    out.append(arrow(XC + 26, XC + 26 + 90, y, OCHRE, 7 * er + 1))
    out.append(f'<circle cx="{XC}" cy="{y}" r="20" fill="none" stroke="{INK}" stroke-width="2"/>')
    out.append(text(XC - 74, y - 14, lab[0]))
    out.append(text(XC + 74, y - 14, lab[1]))
out.append(arrow(XC - 28, XC + 28, 252, BLUE, 2.4))
out.append(text(XC + 40, 257, "v", BLUE))
out.append(text(XC, 126, "light carries off L"))
out.append(text(XC, 286, f"light carries off {back + forth:.2f} L = γL"))

X0, X1, Y0, STEP = 420, 636, 278, 40


def px(f):
    return X1 + log10(f) / 12 * (X1 - X0)


grid = "".join(f"M{px(10.0**-n):.1f} 26V{Y0}" for n in range(0, 13, 3))
out.append(f'<path d="{grid}" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 4"/>')
for i, (name, f) in enumerate(PROCESSES):
    y = 48 + STEP * i
    out.append(f'<path d="M{X0} {y}H{px(f):.1f}" stroke="{BLUE}" stroke-width="2"/>')
    out.append(f'<circle cx="{px(f):.1f}" cy="{y}" r="5.5" fill="{RED}"/>')
    out.append(text(X0 - 8, y + 5, name, anchor="end"))
out.append(f'<path d="M{X0} {Y0}H{X1}" stroke="{INK}"/>')
for n in range(0, 13, 3):
    lab = "1" if n == 0 else f'10<tspan dy="-5" font-size="11">−{n}</tspan>'
    out.append(text(px(10.0**-n), Y0 + 19, lab))
out.append(text((X0 + X1) / 2, Y0 + 43, "fraction of the mass given off"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
