"""Left: electron-neutrino survival probability of solar neutrinos against energy (adiabatic two-flavour
formula, sin^2 theta = 0.305, dm^2 = 7.45e-5 eV^2, production at the centre of the Sun), with the energy
ranges of the main neutrino sources and the detector thresholds. Right: what the three reactions in heavy
water would report for 10 MeV neutrinos if the total flux is 5.16e6 per cm^2 and second.
Used by content/solar-physics/solar-interior/solar-neutrinos.md"""
import sys
from math import hypot, log10, sqrt
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

C2 = 1 - 2 * 0.3046
S2 = sqrt(1 - C2**2)
V, DM2 = 7.73e-12, 7.45e-5  # eV, eV^2


def survival(E):
    """E in MeV."""
    beta = 2 * E * 1e6 * V / DM2
    return 0.5 + 0.5 * C2 * (C2 - beta) / hypot(C2 - beta, S2)


d = Diagram(760, 380)
X0, Y0, W, H = 62, 270, 400, 200
E0, E1 = 0.1, 20


def u(E):
    return log10(E / E0) / log10(E1 / E0)


d.axes(X0, Y0, W, H, [(u(e), str(e)) for e in (0.1, 0.3, 1, 3, 10)],
           [(p / 0.8, f"{p:.1f}") for p in (0, 0.2, 0.4, 0.6, 0.8)])
d.text(X0 + W / 2, Y0 + 34, "neutrino energy (MeV)", size=13)
d.text(X0 - 40, Y0 - H - 34, "probability of arriving as an electron neutrino", size=13, anchor="start")


def px(E, p=0.0):
    return X0 + u(E) * W, Y0 - p / 0.8 * H


for lo, hi, name, col in ((0.1, 0.42, "pp", "blue"), (0.82, 0.90, "Be-7", "ochre"),
                              (3.0, 15, "B-8 (above 3 MeV)", "green")):
    a, b = px(lo)[0], px(hi)[0]
    d.box(a, Y0 - H, b - a, H, fill=PALE[col], stroke="none")
    d.text((a + b) / 2, Y0 - H - 11, name, size=13)
pts = [E0 * (E1 / E0) ** (i / 60) for i in range(61)]
d.shapes.append('<path d="M' + " L".join("%.1f %.1f" % px(e, survival(e)) for e in pts)
                + f'" fill="none" stroke="{RED}" stroke-width="2.5"/>')
for p, s, x, dy in ((1 - S2**2 / 2, "vacuum average 0.58", 0.115, -11), (0.3046, "dense-matter limit 0.30", 0.115, 12)):
    a, b = px(E0, p), px(E1, p)
    d.shapes.append(f'<path d="M{a[0]:.0f} {a[1]:.1f} L{b[0]:.0f} {b[1]:.1f}" stroke="{INK}" stroke-dasharray="5 4"/>')
    d.text(px(x)[0], a[1] + dy, s, size=13, anchor="start")
for k, (e, s) in enumerate(((0.233, "gallium"), (0.814, "chlorine"), (5, "water"))):
    y, a = Y0 + 58 + 18 * k, px(e)[0]
    d.line([(a, y), (px(E1)[0], y)], color=GREY, lw=2, arrow=True)
    d.text(a - 6, y, s, size=13, anchor="end")

P = survival(10)
BX, BW = 545, 46
d.text(BX - 45, Y0 - H - 34, "apparent flux (10⁶ per cm² per s)", size=13, anchor="start")
d.axes(BX - 15, Y0, 215, H, [], [(v / 6, str(v)) for v in (0, 2, 4, 6)])
for k, (name, sub, own, other) in enumerate((("CC", "electron type", P, 0), ("ES", "mostly electron", P, 0.163 * (1 - P)),
                                             ("NC", "all types", P, 1 - P))):
    x = BX + k * 66
    h1, h2 = own * 5.16 / 6 * H, other * 5.16 / 6 * H
    d.box(x, Y0 - h1, BW, h1, fill=PALE["blue"], stroke=BLUE)
    if h2:
        d.box(x, Y0 - h1 - h2, BW, h2, fill=PALE["ochre"], stroke="#B07A2A", dash="4 3")
    d.text(x + BW / 2, Y0 - h1 - h2 - 11, f"{(own + other) * 5.16:.2f}", size=13)
    d.text(x + BW / 2, Y0 + 14, name, size=14, bold=True)
d.box(BX - 15, Y0 + 40, 14, 14, fill=PALE["blue"], stroke=BLUE)
d.text(BX + 6, Y0 + 47, "electron neutrinos", size=13, anchor="start")
d.box(BX - 15, Y0 + 62, 14, 14, fill=PALE["ochre"], stroke="#B07A2A", dash="4 3")
d.text(BX + 6, Y0 + 69, "muon and tau neutrinos", size=13, anchor="start")
d.save(__file__)
