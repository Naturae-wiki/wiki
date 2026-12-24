"""Hierarchy problem: size of the corrections to the Higgs mass parameter mu^2 = m_h^2 / 2.

Left: delta mu^2 / mu^2 against the scale, for a cutoff Lambda in the Standard Model and for a heavy
seesaw neutrino of mass M (m_nu = 0.05 eV); for contrast, the relative QED correction to the electron
mass. Right: the terms 6 y_t^2, -(9 g^2 + 3 g'^2) / 4 and -6 lambda of the coefficient.
Used by content/particle-physics/beyond-the-standard-model/hierarchy-problem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/particle-physics/beyond-the-standard-model/hierarchy-tuning.py
"""
from math import log, log10, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 330
VEV, MW, MZ, MH, MT = 246.22, 80.3625, 91.1879, 125.13, 172.5
MU2, PLANCK = MH ** 2 / 2, 1.2209e19
TOP, GAUGE, HIGGS = 12 * MT ** 2 / VEV ** 2, -3 * (2 * MW ** 2 + MZ ** 2) / VEV ** 2, -3 * MH ** 2 / VEV ** 2
TOTAL = TOP + GAUGE + HIGGS


def cutoff(s):
    return TOTAL / (16 * pi ** 2) * s ** 2 / MU2


def seesaw(s, m_nu=0.05e-9):
    return m_nu * s ** 3 / (4 * pi ** 2 * VEV ** 2) / MU2


def electron(s):
    return 3 / 137.036 / (2 * pi) * log(s / 0.511e-3)


print("coefficient %.2f = %.2f %.2f %.2f; at Planck %.2g" % (TOTAL, TOP, GAUGE, HIGGS, cutoff(PLANCK)))
print("unit ratio at %.0f GeV and %.3g GeV" % ((1 / cutoff(1)) ** 0.5, (1 / seesaw(1)) ** (1 / 3)))


def x(lg):
    return 62 + (lg - 2) / 18 * 340


def y(lg):
    return 270 - (lg + 3) / 39 * 240


SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def ten(k):
    return "1" if k == 0 else "10" + str(k).translate(SUP)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']
ticks = "".join(f"M{x(k):.1f} 270v4" for k in range(3, 20, 4)) + "".join(f"M62 {y(k):.1f}h-4" for k in range(0, 36, 5))
lp = log10(PLANCK)
out.append(f'<path d="M62 30V270H402{ticks}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M62 {y(0):.1f}H402M{x(lp):.1f} 30V270" fill="none" stroke="{INK}" stroke-width=".8" stroke-dasharray="1 3"/>')
for f, color, dash, end in ((cutoff, RED, "", lp), (seesaw, BLUE, ' stroke-dasharray="7 4"', 15.0), (electron, GREEN, ' stroke-dasharray="2 4"', lp)):
    pts = []
    for i in range(41):
        lg = 2 + (end - 2) * i / 40
        val = f(10 ** lg)
        if log10(val) >= -3:
            pts.append(f"{x(lg):.1f},{y(log10(val)):.1f}")
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="2.4"{dash}/>')
out += [f'<text x="{x(k):.1f}" y="288">{ten(k)}</text>' for k in range(3, 20, 4)]
out += [f'<text x="54" y="{y(k) + 4:.1f}" text-anchor="end">{ten(k)}</text>' for k in range(0, 36, 5)]
out.append('<text x="232" y="314">cutoff or heavy mass (GeV)</text>')
out.append('<text transform="translate(14 150) rotate(-90)">correction / required value</text>')
out.append(f'<text x="{x(11.2):.1f}" y="{y(20.5):.1f}" text-anchor="end" fill="{RED}">cutoff</text>')
out.append(f'<text x="{x(13.2):.1f}" y="{y(12):.1f}" text-anchor="start" fill="{BLUE}">heavy neutrino</text>')
out.append(f'<text x="{x(12):.1f}" y="{y(1.2):.1f}" fill="{GREEN}">electron mass</text>')
out.append(f'<text x="{x(lp) - 2:.1f}" y="22">Planck energy</text>')

# --- Right: bars ---
x0, unit = 552, 17


def bar(yy, a, b, color, name, label):
    lo, hi = min(a, b), max(a, b)
    s = f'<rect x="{x0 + lo * unit:.1f}" y="{yy}" width="{(hi - lo) * unit:.1f}" height="22" fill="{color}" fill-opacity=".75" stroke="{color}"/>'
    return s + f'<text x="{x0 - 28}" y="{yy + 15}" text-anchor="end">{name}</text><text x="{x0 + hi * unit + 6:.1f}" y="{yy + 15}" text-anchor="start">{label}</text>'


for yy, val, color, name in ((70, TOP, RED, "top quark"), (112, GAUGE, BLUE, "W and Z"), (154, HIGGS, GREEN, "Higgs"), (206, TOTAL, INK, "sum")):
    out.append(bar(yy, 0, val, color, name, f"{val:.2f}".replace("-", "−")))
out.append(f'<path d="M{x0} 60V238M450 192H684" fill="none" stroke="{INK}"/>')
out.append('<text x="567" y="38">parts of the coefficient</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
