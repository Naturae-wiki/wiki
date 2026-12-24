"""Pions as pseudo-Goldstone bosons: vacuum energy against chiral angle, and masses squared.

Left: energy density of the vacuum of two-flavour QCD against the angle phi of an axial rotation,
E = -(m_u + m_d) S (cos phi - 1), in units of 2 m S, where m is the mean of m_u and m_d and S is the size of the condensate
of one flavour; it is flat for massless quarks. Right: the leading-order law
M^2 = K (m_1 + m_2) for a meson of quarks with masses m_1 and m_2, fixed by the pion and compared
with the kaon. Quark masses (MS-bar, 2 GeV) and meson masses without electromagnetic effects are
from the FLAG Review 2024 (N_f = 2+1).
Used by content/quantum-field-theory/quantum-chromodynamics/chiral-symmetry.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-field-theory/quantum-chromodynamics/pion-mass-and-condensate.py
"""
from math import cos, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 300
M_UD, M_S, M_PI, M_K = 3.387, 92.4, 135.0, 494.6      # MeV
K = M_PI ** 2 / (2 * M_UD)                            # MeV
print(f"K = {K:.0f} MeV, predicted kaon mass {sqrt(K * (M_UD + M_S)):.0f} MeV")

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def frame(x0, x1, y0, y1, fx, fy, xt, yt):
    d = f"M{x0} {y1}V{y0}H{x1}" + "".join(f"M{fx(v):.1f} {y0}v4" for v, _ in xt) + "".join(f"M{x0} {fy(v):.1f}h-4" for v, _ in yt)
    o.append(f'<path d="{d}" stroke="{INK}" fill="none"/>')
    o.extend(f'<text x="{fx(v):.1f}" y="{y0 + 18}" text-anchor="middle">{s}</text>' for v, s in xt)
    o.extend(f'<text x="{x0 - 8}" y="{fy(v) + 4:.1f}" text-anchor="end">{s}</text>' for v, s in yt)


# --- Left ---
ax = lambda p: 65 + (p + pi) / (2 * pi) * 235
ay = lambda e: 235 - e / 2.3 * 200
frame(65, 300, 235, 30, ax, ay, ((-pi, "−π"), (0, "0"), (pi, "π")), ((0, "0"), (1, "1"), (2, "2")))
o.append('<polyline points="' + " ".join(f"{ax(i * pi / 30):.1f},{ay(1 - cos(i * pi / 30)):.1f}" for i in range(-30, 31)) +
         f'" fill="none" stroke="{RED}" stroke-width="2.5"/>')
o.append(f'<path d="M65 {ay(0) - 2}H300" stroke="{BLUE}" stroke-width="3" stroke-dasharray="7 4"/>')
o.append(f'<circle cx="{ax(0):.1f}" cy="{ay(0) - 8}" r="6" fill="{INK}"/>')
o.append(f'<text x="{ax(0):.0f}" y="{ay(1.75):.0f}" text-anchor="middle" fill="{RED}">massive quarks:</text>'
         f'<text x="{ax(0):.0f}" y="{ay(1.75) + 15:.0f}" text-anchor="middle" fill="{RED}">one minimum</text>')
o.append(f'<text x="{ax(0):.0f}" y="{ay(0) - 62:.0f}" text-anchor="middle" fill="{BLUE}">massless: flat</text>')
o.append(f'<text x="{ax(0):.0f}" y="282" text-anchor="middle">chiral angle φ</text>')
o.append(f'<text transform="translate(24 {ay(1.15):.0f}) rotate(-90)" text-anchor="middle">energy density / 2mΣ</text>')

# --- Right ---
bx = lambda m: 410 + m / 110 * 250
by = lambda y: 235 - y / 0.3 * 200
frame(410, 660, 235, 30, bx, by, [(v, str(v)) for v in range(0, 101, 25)], [(v / 10, f"{v / 10:g}") for v in range(4)])
o.append(f'<path d="M{bx(0):.1f} {by(0):.1f}L{bx(108):.1f} {by(K * 108 / 1e6):.1f}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
o.append(f'<circle cx="{bx(2 * M_UD):.1f}" cy="{by(M_PI ** 2 / 1e6):.1f}" r="5" fill="{RED}"/>')
kx, ky = bx(M_UD + M_S), by(M_K ** 2 / 1e6)
o.append(f'<rect x="{kx - 5:.1f}" y="{ky - 5:.1f}" width="10" height="10" fill="{GREEN}"/>')
o.append(f'<text x="{bx(2 * M_UD) + 12:.0f}" y="{by(M_PI ** 2 / 1e6) + 8:.0f}" fill="{RED}">π, 135 MeV</text>')
o.append(f'<text x="{kx + 4:.0f}" y="{ky + 40:.0f}" fill="{GREEN}" text-anchor="middle">K, 495 MeV</text>')
o.append(f'<text x="{bx(62):.0f}" y="{by(.21):.0f}" fill="{BLUE}" text-anchor="end">line through the pion</text>')
o.append(f'<text x="{bx(55):.0f}" y="282" text-anchor="middle">sum of the two quark masses (MeV)</text>')
o.append(f'<text transform="translate(368 {by(.15):.0f}) rotate(-90)" text-anchor="middle">meson mass squared (GeV²)</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
