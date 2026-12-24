"""X-ray levels of copper and the Moseley plot.

Left: energy of a copper atom with one vacancy in the shell named on the right (log scale), and
the X-ray lines, each a transition that moves the vacancy outwards. Right: square root of the
photon energy against Z for the K-alpha1 and L-alpha1 lines, with the straight lines of Moseley's
law for screening constants 1 and 7.35. Energies in eV from the public-domain XrayDB tables.
Used by content/atomic-molecular-optical-physics/many-electron-atoms/x-ray-spectra-and-moseleys-law.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/many-electron-atoms/moseley-plot.py
"""
from math import log10, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
RY = 13.605693
KA = {11: 1040, 13: 1486, 16: 2310, 20: 3692, 24: 5415, 26: 6405, 29: 8046, 33: 10543, 37:
      13396, 42: 17480, 47: 22163, 51: 26359, 56: 32194, 60: 37361, 65: 44482, 70: 52388, 74:
      59318, 79: 68806, 82: 74970, 88: 88478, 92: 98440}
LA = {29: 928, 33: 1282, 37: 1692, 42: 2292, 47: 2983, 51: 3604, 56: 4466, 60: 5228, 65:
      6273, 70: 7416, 74: 8398, 79: 9713, 82: 10551, 88: 12339, 92: 13614}
CU = {"K": 8979.0, "L₁": 1096.7, "L₂": 952.3, "L₃": 932.7, "M₂,₃": 75.1, "M₄,₅": 5.0}
W, H, TOP, BOT = 700, 350, 44, 306


def ly(e):
    return BOT - (log10(e) - 0.4) / 3.7 * (BOT - TOP)


def x(z):
    return 372 + z / 95 * 316


def y(root):
    return BOT - root / 330 * (BOT - TOP)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" '
       f'markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="{INK}"/></marker></defs>']
ticks = "".join(f"M46 {ly(10 ** k):.1f}h-4" for k in range(1, 5))
out.append(f'<path d="M46 {TOP}V{BOT}{ticks}" fill="none" stroke="{INK}"/>')
for k in range(1, 5):
    out.append(f'<text x="39" y="{ly(10 ** k) + 4:.1f}" text-anchor="end">{10 ** k}</text>')
out.append('<text x="4" y="16">Cu: energy with one vacancy (eV)</text>')
for s, e in CU.items():
    dy = {"L₁": -3, "L₃": 11}.get(s, 4)
    out.append(f'<path d="M60 {ly(e):.1f}H250" stroke="{INK}" stroke-width="1.3"/>')
    lab = "L₂" if s == "L₂" else s
    pos = 274 if s == "L₂" else 256
    out.append(f'<text x="{pos}" y="{ly(e) + dy:.1f}">{lab}</text>')
for xx, a, b, lab, c, dash in ((84, "K", "L₃", "Kα₁", RED, ""), (122, "K", "L₂", "Kα₂", RED, ""),
                               (166, "K", "M₂,₃", "Kβ", GREEN, "6 3"),
                               (216, "L₃", "M₄,₅", "Lα", BLUE, "2 3")):
    y1, y2 = ly(CU[a]), ly(CU[b])
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{xx} {y1:.1f}V{y2 - 1:.1f}" stroke="{c}" stroke-width="1.8"{d} '
               f'marker-end="url(#a)"/>')
    ty = (y1 + (y2 if b[0] == "L" else ly(1300))) / 2 if a == "K" else y1 + 0.3 * (y2 - y1)
    out.append(f'<text x="{xx + 5}" y="{ty + 4:.1f}" fill="{c}">{lab}</text>')

ticks = "".join(f"M{x(z):.1f} {BOT}v4" for z in range(0, 81, 20))
ticks += "".join(f"M{x(0):.1f} {y(r):.1f}h-4" for r in (0, 100, 200, 300))
out.append(f'<path d="M{x(0):.1f} {TOP}V{BOT}H{x(95):.1f}{ticks}" fill="none" stroke="{INK}"/>')
for z in range(0, 81, 20):
    out.append(f'<text x="{x(z):.1f}" y="{BOT + 18}" text-anchor="middle">{z}</text>')
for r in (0, 100, 200, 300):
    out.append(f'<text x="{x(0) - 7:.1f}" y="{y(r) + 4:.1f}" text-anchor="end">{r}</text>')
out.append(f'<text x="336" y="16">√(photon energy), in √eV</text>'
           f'<text x="530" y="{H - 8}" text-anchor="middle">atomic number Z</text>')
for coef, sig, c, dash in ((3 / 4, 1.0, RED, ""), (5 / 36, 7.35, BLUE, ' stroke-dasharray="6 3"')):
    k = sqrt(coef * RY)
    out.append(f'<path d="M{x(sig):.1f} {y(0):.1f}L{x(94):.1f} {y(k * (94 - sig)):.1f}" '
               f'stroke="{c}" stroke-width="1.3"{dash}/>')
for z, e in KA.items():
    out.append(f'<circle cx="{x(z):.1f}" cy="{y(sqrt(e)):.1f}" r="2.8" fill="{RED}"/>')
sq = "".join(f"M{x(z) - 2.6:.1f} {y(sqrt(e)) - 2.6:.1f}h5.2v5.2h-5.2z" for z, e in LA.items())
out.append(f'<path d="{sq}" fill="{BLUE}"/>')
out.append(f'<text x="{x(28):.1f}" y="{y(205):.1f}" fill="{RED}">Kα₁, line: σ = 1</text>'
           f'<text x="{x(52):.1f}" y="{y(32):.1f}" fill="{BLUE}">Lα₁, line: σ = 7.35</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
