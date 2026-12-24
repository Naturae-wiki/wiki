"""Mass attenuation coefficient mu/rho of water and lead from 10 keV to 10 MeV.

Points: NIST X-ray mass attenuation coefficients (Hubbell and Seltzer, NIST Standard Reference
Database 126), narrow-beam total values including coherent scattering, read from the NIST tables
for water (liquid) and lead (Z = 82), joined by straight lines. Lead jumps at its K edge, 88.0 keV;
its L edges lie between the first two tabulated points and are not drawn.
Dashed curve: the Compton part for water, computed here from the Klein-Nishina total cross
section per electron times the number of electrons per gram, N_A Z/A with Z/A = 10/18.015.
Above about 0.1 MeV it accounts for almost all of water's attenuation. The dotted line marks the
pair-production threshold 2 m_e c^2 = 1.022 MeV.
Used by content/nuclear-physics/radiation-matter-interaction/photon-attenuation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/nuclear-physics/radiation-matter-interaction/mass-attenuation-water-lead.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 400
X0, X1, Y0, Y1 = 80, 630, 345, 25
EMIN, EMAX, MMIN, MMAX = 0.01, 10.0, 0.01, 200.0
ME = 0.51099895        # electron rest energy, MeV
RE = 2.8179403262e-13  # classical electron radius, cm
NA = 6.02214076e23

# (E in MeV, mu/rho in cm^2/g), NIST tables.
WATER = [(0.01, 5.329), (0.02, 0.8096), (0.03, 0.3756), (0.05, 0.2269), (0.06, 0.2059), (0.08, 0.1837),
         (0.1, 0.1707), (0.15, 0.1505), (0.2, 0.1370), (0.3, 0.1186), (0.4, 0.1061), (0.5, 0.09687),
         (0.6, 0.08956), (0.8, 0.07865), (1.0, 0.07072), (1.25, 0.06323), (1.5, 0.05754), (2, 0.04942),
         (3, 0.03969), (4, 0.03403), (5, 0.03031), (6, 0.02770), (8, 0.02429), (10, 0.02219)]
LEAD = [(0.01, 130.6), (0.02, 86.36), (0.03, 30.32), (0.05, 8.041), (0.06, 5.021), (0.08, 2.419),
        (0.0880045, 1.910), (0.0880045, 7.683), (0.1, 5.549), (0.15, 2.014), (0.2, 0.9985), (0.3, 0.4031),
        (0.4, 0.2323), (0.5, 0.1614), (0.6, 0.1248), (0.8, 0.08870), (1.0, 0.07102), (1.25, 0.05876),
        (1.5, 0.05222), (2, 0.04606), (3, 0.04234), (4, 0.04197), (5, 0.04272), (6, 0.04391), (8, 0.04675),
        (10, 0.04972)]


def klein_nishina(e_mev):
    """Total Compton cross section per free electron, cm^2."""
    k = e_mev / ME
    l = math.log(1 + 2 * k)
    return 2 * math.pi * RE ** 2 * ((1 + k) / k ** 2 * (2 * (1 + k) / (1 + 2 * k) - l / k)
                                    + l / (2 * k) - (1 + 3 * k) / (1 + 2 * k) ** 2)


def px(e):
    return round(X0 + (X1 - X0) * math.log10(e / EMIN) / math.log10(EMAX / EMIN))


def py(m):
    return round(Y0 - (Y0 - Y1) * math.log10(m / MMIN) / math.log10(MMAX / MMIN))


def main():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    s.append(f'<rect x="{X0}" y="{Y1}" width="{X1 - X0}" height="{Y0 - Y1}" fill="none" stroke="{INK}"/>')
    for e, lab in [(0.01, "0.01"), (0.1, "0.1"), (1, "1"), (10, "10")]:
        s.append(f'<path d="M{px(e)} {Y0}v6" stroke="{INK}"/>'
                 f'<text x="{px(e)}" y="{Y0 + 20}" text-anchor="middle">{lab}</text>')
    for m, lab in [(0.01, "0.01"), (0.1, "0.1"), (1, "1"), (10, "10"), (100, "100")]:
        s.append(f'<path d="M{X0 - 6} {py(m)}h6" stroke="{INK}"/>'
                 f'<path d="M{X0} {py(m)}H{X1}" stroke="{INK}" stroke-opacity="0.12"/>'
                 f'<text x="{X0 - 10}" y="{py(m) + 4}" text-anchor="end">{lab}</text>')
    s.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 44}" text-anchor="middle">photon energy (MeV)</text>'
             f'<text x="24" y="{(Y0 + Y1) // 2}" text-anchor="middle" '
             f'transform="rotate(-90 24 {(Y0 + Y1) // 2})">mass attenuation coefficient μ/ρ (cm²/g)</text>')
    # Pair threshold.
    xp = px(2 * ME)
    s.append(f'<path d="M{xp} {Y1}V{Y0}" stroke="{GREEN}" stroke-width="1.3" stroke-dasharray="2 3"/>'
             f'<text x="{xp + 5}" y="{Y1 + 16}" fill="{GREEN}" font-size="11">pair threshold</text>'
             f'<text x="{xp + 5}" y="{Y1 + 30}" fill="{GREEN}" font-size="11">2mₑc² = {2 * ME:.3f} MeV</text>')
    # Klein-Nishina Compton part for water.
    epw = NA * 10 / 18.015
    pts = []
    for i in range(121):
        e = 0.03 * (EMAX / 0.03) ** (i / 120)
        pts.append(f"{px(e)},{py(klein_nishina(e) * epw)}")
    s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{OCHRE}" stroke-width="2" '
             f'stroke-dasharray="7 4"/>')
    # Data.
    for data, color, marker in [(WATER, BLUE, "circle"), (LEAD, RED, "square")]:
        line = " ".join(f"{px(e)},{py(m)}" for e, m in data)
        s.append(f'<polyline points="{line}" fill="none" stroke="{color}" stroke-width="1.8"/>')
        for e, m in data:
            if marker == "circle":
                s.append(f'<circle cx="{px(e)}" cy="{py(m)}" r="3" fill="{color}"/>')
            else:
                s.append(f'<rect x="{px(e) - 3}" y="{py(m) - 3}" width="6" height="6" fill="{color}"/>')
    # Labels.
    s.append(f'<text x="{px(0.2) + 8}" y="{py(0.9985) - 8}" fill="{RED}">lead</text>'
             f'<text x="{px(0.088) + 8}" y="{py(7.683) - 4}" fill="{RED}" font-size="11">K edge 88 keV</text>'
             f'<text x="{px(0.02) + 8}" y="{py(0.8096) + 18}" fill="{BLUE}">water</text>'
             f'<text x="{px(0.3) - 50}" y="{py(0.05) + 4}" fill="{OCHRE}" font-size="11">Compton part of water</text>'
             f'<text x="{px(0.3) - 50}" y="{py(0.05) + 18}" fill="{OCHRE}" font-size="11">(Klein–Nishina)</text>')
    # Region labels.
    s.append(f'<text x="{px(0.015)}" y="{Y0 - 10}" font-size="11">photoelectric</text>'
             f'<text x="{px(0.25)}" y="{Y0 - 10}" font-size="11">Compton</text>'
             f'<text x="{px(3.5)}" y="{Y0 - 10}" font-size="11">pairs (lead)</text>')
    s.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(s) + "\n")


if __name__ == "__main__":
    main()
