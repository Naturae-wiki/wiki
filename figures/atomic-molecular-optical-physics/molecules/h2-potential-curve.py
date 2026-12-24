"""Born-Oppenheimer potential curve of H2 and the vibrational levels of H2 and D2 on it.

The curve is a Morse potential V(r) = De (1 - exp(-a (r - re)))^2 with De = 4.744 eV,
re = 0.741 angstrom (0.0741 nm) and a = 1.945 per angstrom (fitted to the H2 vibrational wavenumber
4401 per cm). The levels are the Morse energies E_n = hw (n + 1/2) - [hw (n + 1/2)]^2 / (4 De),
with hw = 0.546 eV for H2 and hw / sqrt(2) = 0.386 eV for D2: the same curve serves both
isotopes, because the electronic problem does not depend on the nuclear masses.
Used by content/atomic-molecular-optical-physics/molecules/born-oppenheimer-approximation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/molecules/h2-potential-curve.py
"""
from math import exp, log, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 340
PX0, PX1, PY0, PY1 = 80, 640, 290, 30       # plot box, pixels
R_MIN, R_MAX = 0.3, 3.0                      # bond length range, angstrom (labelled in nm)
E_MIN, E_MAX = 0.0, 6.0                      # energy range, eV (zero at the well bottom)
DE, RE, A = 4.744, 0.741, 1.945              # Morse parameters (eV, angstrom, 1/angstrom)
HW_H2 = 0.5457                               # vibrational quantum of H2, eV
N_LEVELS = 4


def V(r):
    return DE * (1 - exp(-A * (r - RE))) ** 2


def level(hw, n):
    x = hw * (n + 0.5)
    return x - x * x / (4 * DE)


def turning_points(E):
    """Inner and outer r where V(r) = E (E < DE)."""
    s = sqrt(E / DE)
    return RE - log(1 + s) / A, RE - log(1 - s) / A


def gx(r):
    return PX0 + (PX1 - PX0) * (r - R_MIN) / (R_MAX - R_MIN)


def gy(E):
    return PY0 - (PY0 - PY1) * (E - E_MIN) / (E_MAX - E_MIN)


def text(x, y, s, colour=INK, size=13, anchor="middle", italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{st}>{s}</text>')


def seg(x0, y0, x1, y1, colour=INK, width=1.4, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{extra}/>')


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif">']
parts += [seg(PX0, PY0, PX1 + 6, PY0), seg(PX0, PY0, PX0, PY1 - 6)]
for r in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0):
    parts += [seg(gx(r), PY0, gx(r), PY0 + 5), text(gx(r), PY0 + 19, f"{r / 10:g}", INK, 12)]
for E in range(0, 7):
    parts += [seg(PX0 - 5, gy(E), PX0, gy(E)), text(PX0 - 9, gy(E) + 4, str(E), INK, 12, "end")]
parts += [text((PX0 + PX1) / 2, PY0 + 40, "internuclear distance r (nm)", INK, 13),
          text(PX0 - 46, (PY0 + PY1) / 2, "energy (eV)", INK, 13, "middle")]
parts[-1] = parts[-1].replace("<text ", f'<text transform="rotate(-90 {PX0 - 46} {(PY0 + PY1) / 2})" ', 1)
# Dissociation limit.
parts += [seg(PX0, gy(DE), PX1, gy(DE), INK, 1, "3 3"), text(PX1, gy(DE) - 7, "H + H", INK, 12, "end")]
# Potential curve.
pts = []
r = 0.42
while r <= R_MAX + 1e-9:
    pts.append(f"{gx(r):.1f},{gy(V(r)):.1f}")
    r += 0.02
parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{INK}" stroke-width="2.2"/>')
# Vibrational levels: H2 solid red, D2 dashed blue, each spanning the well at its energy.
for hw, colour, dash, name, side in ((HW_H2, RED, "", "H₂", "left"), (HW_H2 / sqrt(2), BLUE, "6 3", "D₂", "right")):
    for n in range(N_LEVELS):
        E = level(hw, n)
        r1, r2 = turning_points(E)
        parts.append(seg(gx(r1), gy(E), gx(r2), gy(E), colour, 1.8, dash))
    E0 = level(hw, 0)
    r1, r2 = turning_points(E0)
    if side == "left":
        parts.append(text(gx(r1) - 6, gy(E0) + 4, f"{name}: v = 0", colour, 12, "end"))
    else:
        parts.append(text(gx(r2) + 10, gy(E0) + 4, f"{name}: v = 0", colour, 12, "start"))
# Annotations: well depth and dissociation energies.
xa = gx(2.2)
parts += [seg(xa, gy(0), xa, gy(DE), OCHRE, 1.4), seg(xa - 5, gy(0), xa + 5, gy(0), OCHRE, 1.4),
          text(xa + 8, gy(DE / 2), "Dₑ = 4.74 eV", OCHRE, 12, "start"),
          text(gx(2.2) + 8, gy(DE / 2) + 18, "(well depth)", OCHRE, 12, "start"),
          ]
parts += [text(gx(0.9), gy(5.75), "H₂ levels: solid", RED, 12, "start"),
          text(gx(1.6), gy(5.75), "D₂ levels: dashed", BLUE, 12, "start"),
          text(gx(2.3), gy(5.75), "same curve V(r) for both", INK, 12, "start")]
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
