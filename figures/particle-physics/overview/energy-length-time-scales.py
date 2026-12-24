"""Energy, length and time scales linked by natural units.

With hbar = c = 1 an energy E fixes a length hbar c / E and a time hbar / E. The three
logarithmic axes share one horizontal position: hbar c = 197.327 MeV fm and
hbar = 6.582e-16 eV s. Marked energies: thermal energy k_B T at 300 K (0.0259 eV), the
binding energy of hydrogen (13.6 eV), the electron, charged pion and proton masses
(0.511, 139.6 and 938.3 MeV), the Z boson mass (91.19 GeV) and the LHC collision energy
(13.6 TeV).
Used by content/particle-physics/overview/natural-units.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/particle-physics/overview/energy-length-time-scales.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
HBARC = 1.97327e-7  # eV m
HBAR = 6.582120e-16  # eV s
W, H = 680, 360
X0, X1 = 130, 660
E_LO, E_HI = -3.0, 14.0  # log10 of energy in eV
Y_E, Y_L, Y_T = 170, 240, 310
MARKS = [  # label, energy in eV, label row
    ("room-temperature kT", 0.02585, 0),
    ("hydrogen binding", 13.6, 1),
    ("electron mass", 0.511e6, 0),
    ("pion mass", 139.6e6, 1),
    ("proton mass", 938.3e6, 0),
    ("Z boson mass", 91.19e9, 1),
    ("LHC collisions", 13.6e12, 0),
]
SUP = str.maketrans("-0123456789", "\u207b\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079")

gx = lambda log_e: X0 + (X1 - X0) * (log_e - E_LO) / (E_HI - E_LO)


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def seg(x0, y0, x1, y1, colour=INK, width=1.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{d}/>')


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif">']
for log_e, label, row in [(math.log10(e), lab, r) for lab, e, r in MARKS]:
    x = gx(log_e)
    top = 92 if row == 0 else 128
    parts.append(seg(x, top + 6, x, Y_T, OCHRE, 1, "3 3"))
    parts.append(text(x, top, label, OCHRE, 11))
    parts.append(f'<circle cx="{x:.1f}" cy="{Y_E}" r="4" fill="{RED}"/>')
axes = [
    (Y_E, "energy E", RED, [(-3, "1 meV"), (0, "1 eV"), (3, "1 keV"), (6, "1 MeV"), (9, "1 GeV"), (12, "1 TeV")]),
    (Y_L, "length \u0127c / E", BLUE, [(math.log10(HBARC / 10.0 ** n),
                                        {-6: "1 \u03bcm", -9: "1 nm", -12: "1 pm", -15: "1 fm"}.get(n, f"10{str(n).translate(SUP)} m"))
                                       for n in (-6, -9, -12, -15, -18)]),
    (Y_T, "time \u0127 / E", GREEN, [(math.log10(HBAR / 10.0 ** n),
                                      {-15: "1 fs", -18: "1 as"}.get(n, f"10{str(n).translate(SUP)} s"))
                                     for n in (-15, -18, -21, -24, -27)]),
]
for y, name, colour, ticks in axes:
    parts.append(seg(X0, y, X1, y, colour, 1.6))
    parts.append(text(X0 - 12, y + 4, name, colour, 12, "end"))
    for log_e, lab in ticks:
        x = gx(log_e)
        parts += [seg(x, y - 4, x, y + 4, colour, 1.4), text(x, y + 18, lab, colour, 11)]
parts += [text(W / 2, 30, "one scale for energy, length and time when \u0127 = c = 1", INK, 14),
          text(W / 2, 50, "higher energy probes shorter distances and shorter times", INK, 12)]
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
