"""Fusion cross sections and the Gamow peak.

Left: cross sections against centre-of-mass energy from the parametrization of H.-S. Bosch and
G. M. Hale (Nuclear Fusion 32, 611, 1992): D+T, D+3He and the sum of the two D+D branches.
Right: the Boltzmann factor, the tunnelling factor and their product for two protons at 15 million
kelvin; each curve is scaled as stated in the figure.
Used by content/nuclear-physics/nuclear-reactions/nuclear-fusion.md.

Run: python figures/nuclear-physics/nuclear-reactions/fusion-cross-sections-and-gamow-peak.py
"""
from math import exp, log10, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 720, 330
Y0, Y1 = 272, 34
BH = {  # B_G in sqrt(keV); numerator and denominator coefficients of S(E), E in keV, S in keV mb
    "DT": (34.3827, (6.927e4, 7.454e8, 2.050e6, 5.2002e4), (6.38e1, -9.95e-1, 6.981e-5, 1.728e-4)),
    "DDp": (31.3970, (5.5576e4, 2.1054e2, -3.2638e-2, 1.4987e-6, 1.8181e-10), ()),
    "DDn": (31.3970, (5.3701e4, 3.3027e2, -1.2706e-1, 2.9327e-5, -2.5151e-9), ()),
    "DHe": (68.7508, (5.7501e6, 2.5226e3, 4.5566e1), (-3.1995e-3, -8.5530e-6, 5.9014e-8))}
KT, EG = 1.2926, 493.40  # keV: 15 million kelvin; Gamow energy of two protons


def sigma(name, e):
    """Cross section in barn at centre-of-mass energy e in keV."""
    bg, a, b = BH[name]
    s = sum(c * e ** i for i, c in enumerate(a)) / (1 + sum(c * e ** (i + 1) for i, c in enumerate(b)))
    return s / (e * exp(bg / sqrt(e))) / 1000


def px(e): return 62 + (log10(e) - log10(3)) / (log10(500) - log10(3)) * 290
def py(s): return Y0 - (log10(s) + 6) / 7 * (Y0 - Y1)
def gx(e): return 420 + e / 20 * 285
def gy(v): return Y0 - v * (Y0 - Y1) / 1.08


if __name__ == "__main__":
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
         f'<path d="M62 {Y1 - 4}V{Y0}H354M420 {Y1 - 4}V{Y0}H708" fill="none" stroke="{INK}"/>']
    t = "".join(f"M{px(e):.1f} {Y0}v5" for e in (3, 10, 30, 100, 300))
    t += "".join(f"M62 {py(10.0 ** k):.1f}h-5" for k in range(-6, 2))
    t += "".join(f"M{gx(e):.1f} {Y0}v5" for e in range(0, 21, 5))
    o.append(f'<path d="{t}" stroke="{INK}"/>')
    o += [f'<text x="{px(e):.1f}" y="{Y0 + 18}" text-anchor="middle">{e}</text>' for e in (3, 10, 30, 100, 300)]
    o += [f'<text x="{gx(e):.1f}" y="{Y0 + 18}" text-anchor="middle">{e}</text>' for e in range(0, 21, 5)]
    for k, s in ((-6, "10⁻⁶"), (-4, "10⁻⁴"), (-2, "10⁻²"), (0, "1")):
        o.append(f'<text x="53" y="{py(10.0 ** k) + 4:.1f}" text-anchor="end">{s}</text>')
    for names, c, d in ((("DT",), RED, ""), (("DDp", "DDn"), BLUE, "8 4"), (("DHe",), GREEN, "2 3")):
        pts = []
        for i in range(71):
            e = 3 * (500 / 3) ** (i / 70)
            s = sum(sigma(n, e) for n in names)
            if s > 1e-6:
                pts.append(f"{px(e):.1f},{py(s):.1f}")
        o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{c}" stroke-width="2"'
                 + (f' stroke-dasharray="{d}"' if d else "") + "/>")
    o.append(f'<text x="{px(13):.0f}" y="{py(1.2):.0f}" fill="{RED}">D + T</text>'
             f'<text x="{px(180):.0f}" y="{py(.022):.0f}" fill="{BLUE}">D + D</text>'
             f'<text x="{px(33):.0f}" y="{py(1.2e-4):.0f}" fill="{GREEN}">D + ³He</text>'
             f'<text x="207" y="{Y0 + 42}" text-anchor="middle">centre-of-mass energy, keV</text>'
             '<text x="8" y="16">cross section, barn</text>')
    # right
    e0 = (EG * KT * KT / 4) ** (1 / 3)
    top = exp(-e0 / KT - sqrt(EG / e0))
    es = [.1 * i for i in range(1, 201, 2)]
    pk = " ".join(f"{gx(e):.1f},{gy(exp(-e / KT - sqrt(EG / e)) / top):.1f}" for e in es)
    o.append(f'<polygon points="{gx(0):.1f},{Y0} {pk} {gx(20):.1f},{Y0}" fill="{RED}" fill-opacity="0.15"/>'
             f'<polyline points="{pk}" fill="none" stroke="{RED}" stroke-width="2"/>')
    bo = " ".join(f"{gx(e):.1f},{gy(exp(-e / KT)):.1f}" for e in [0] + es[:70])
    o.append(f'<polyline points="{bo}" fill="none" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="8 4"/>')
    g20 = exp(-sqrt(EG / 20))
    tu = " ".join(f"{gx(e):.1f},{gy(exp(-sqrt(EG / e)) / g20):.1f}" for e in es)
    o.append(f'<polyline points="{tu}" fill="none" stroke="{GREEN}" stroke-width="1.6" stroke-dasharray="2 3"/>')
    o.append(f'<path d="M{gx(e0):.1f} {gy(1):.1f}V{Y0}" stroke="{INK}" stroke-dasharray="2 3"/>'
             f'<text x="{gx(e0) + 5:.1f}" y="{Y0 - 12}">{e0:.1f}</text>'
             f'<text x="{gx(1.7):.0f}" y="{gy(.99):.0f}" fill="{BLUE}">Boltz-</text>'
             f'<text x="{gx(1.7):.0f}" y="{gy(.93):.0f}" fill="{BLUE}">mann</text>'
             f'<text x="{gx(8.6):.0f}" y="{gy(.9):.0f}" fill="{RED}">product</text>'
             f'<text x="{gx(12.6):.0f}" y="{gy(.52):.0f}" text-anchor="middle" fill="{GREEN}">tunnelling</text>'
             f'<text x="564" y="{Y0 + 42}" text-anchor="middle">centre-of-mass energy, keV</text>'
             '<text x="712" y="16" text-anchor="end">p + p at 15 million kelvin, curves rescaled</text></svg>')
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
