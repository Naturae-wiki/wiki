"""Binding energy per nucleon against mass number.

Left: 43 nuclides from deuterium to uranium-238. Right: the region of the maximum, enlarged.
Every point is computed from the atomic mass, B = Z m(1H) + N m(n) - m(atom), with masses in u
from the 2020 atomic mass evaluation (AME2020).
Used by content/nuclear-physics/nuclear-properties/nuclear-binding-energy.md.

Run: python figures/nuclear-physics/nuclear-properties/binding-energy-per-nucleon.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 720, 330
Y0, Y1 = 272, 30
U, MH, MN = 931.49410372, 1.0078250319, 1.00866491606
NUCLIDES = [  # Z, A, atomic mass in u
    (1, 2, 2.01410177784), (1, 3, 3.01604928132), (2, 3, 3.01602932197), (2, 4, 4.00260325413),
    (3, 6, 6.0151228874), (3, 7, 7.016003434), (4, 9, 9.01218306), (5, 11, 11.009305167),
    (6, 12, 12.0), (6, 13, 13.00335483534), (7, 14, 14.00307400425), (8, 16, 15.9949146193),
    (8, 17, 16.999131756), (9, 19, 18.9984031621), (10, 20, 19.9924401753),
    (12, 24, 23.985041689), (14, 28, 27.9769265344), (16, 32, 31.9720711735),
    (20, 40, 39.962590851), (22, 48, 47.94794068), (24, 52, 51.94050471), (26, 56, 55.93493554),
    (28, 62, 61.9283448), (30, 64, 63.9291418), (32, 74, 73.921177761), (36, 84, 83.911497727),
    (40, 90, 89.90469876), (42, 98, 97.90540361), (50, 118, 117.9016066), (50, 120, 119.9022026),
    (54, 132, 131.904155083), (56, 138, 137.90524706), (60, 142, 141.9077288),
    (62, 152, 151.9197386), (64, 158, 157.9241112), (68, 166, 165.9303011),
    (72, 178, 177.9437083), (74, 184, 183.9509332), (78, 195, 194.9647943),
    (82, 208, 207.976652), (90, 232, 232.0380536), (92, 235, 235.0439281), (92, 238, 238.0507869)]
PEAK = [
    (22, 50, 49.94478562), (24, 52, 51.94050471), (24, 53, 52.9406463),
    (24, 54, 53.93887736), (25, 55, 54.93804304), (26, 56, 55.93493554),
    (26, 57, 56.93539195), (26, 58, 57.9332736), (27, 59, 58.9331935),
    (28, 58, 57.9353417), (28, 60, 59.9307851), (28, 61, 60.9310548),
    (28, 62, 61.9283448), (28, 64, 63.9279662), (29, 63, 62.9295971),
    (29, 65, 64.9277895), (30, 64, 63.9291418), (30, 66, 65.9260336)]


def b_per_a(z, a, m):
    """Binding energy per nucleon in MeV."""
    return (z * MH + (a - z) * MN - m) * U / a


def x1(a): return 50 + a / 250 * 350
def y1(b): return Y0 - b / 9.5 * (Y0 - Y1)
def x2(a): return 478 + (a - 49) / 20 * 226
def y2(b): return Y0 - (b - 8.72) / 0.09 * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M50 {Y1 - 8}V{Y0}H404M478 {Y1 - 8}V{Y0}H708"/>']
t = "".join(f"M{x1(a):.1f} {Y0}v4" for a in range(0, 251, 50))
t += "".join(f"M50 {y1(b):.1f}h-4" for b in range(0, 10, 2))
t += "".join(f"M{x2(a):.1f} {Y0}v4" for a in range(50, 70, 5))
t += "".join(f"M478 {y2(8.72 + 0.02 * k):.1f}h-4" for k in range(5))
out.append(f'<path d="{t}"/>')
line = " ".join(f"{x1(a):.1f},{y1(b_per_a(z, a, m)):.1f}" for z, a, m in NUCLIDES if (z, a) != (2, 3))
out.append(f'<polyline points="{line}" stroke="{BLUE}"/>')
out.append("</g>")
out.append(f'<g fill="{BLUE}">' + "".join(
    f'<circle cx="{x1(a):.1f}" cy="{y1(b_per_a(z, a, m)):.1f}" r="2.4"/>' for z, a, m in NUCLIDES) + "</g>")
# arrows: fusion and fission both climb the curve
out.append(f'<g fill="none" stroke-width="2"><path d="M88 238V178M83 187l5 -9l5 9" stroke="{RED}"/>'
           f'<path d="M372 122L262 104M272 101l-10 3l8 7" stroke="{GREEN}" stroke-dasharray="6 3"/></g>')
out.append(f'<text x="98" y="212" fill="{RED}">fusion of light nuclei</text>')
out.append(f'<text x="318" y="138" fill="{GREEN}" text-anchor="middle">fission of heavy nuclei</text>')
NAMES = {(1, 2): ("²H", 7, 4), (2, 4): ("⁴He", -30, -3), (3, 6): ("⁶Li", 7, 8), (6, 12): ("¹²C", 8, 24),
         (8, 16): ("¹⁶O", -14, -15), (26, 56): ("⁵⁶Fe", -12, -10), (50, 120): ("¹²⁰Sn", -14, -10),
         (82, 208): ("²⁰⁸Pb", -16, -10), (92, 238): ("²³⁸U", -12, -10)}
for z, a, m in NUCLIDES:
    if (z, a) in NAMES:
        s, dx, dy = NAMES[z, a]
        out.append(f'<text x="{x1(a) + dx:.1f}" y="{y1(b_per_a(z, a, m)) + dy:.1f}">{s}</text>')
SYM = {24: "Cr", 25: "Mn", 26: "Fe", 27: "Co", 28: "Ni", 29: "Cu", 30: "Zn", 22: "Ti"}
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
OFFSET = {(26, 56): (-12, -8), (26, 58): (4, -8), (27, 59): (2, 16), (29, 65): (2, 16), (30, 66): (6, -8)}
BEST = {(28, 62), (26, 58), (26, 56)}
for z, a, m in PEAK:
    x, y = x2(a), y2(b_per_a(z, a, m))
    if (z, a) in BEST:
        out.append(f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{RED}"/>')
    else:
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{BLUE}"/>')
    w = ' font-weight="bold"' if (z, a) in BEST else ""
    dx, dy = OFFSET.get((z, a), (0, -8))
    out.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="middle" font-size="11"{w}>'
               f'{str(a).translate(SUP)}{SYM[z]}</text>')
out.append('<g text-anchor="middle">')
for a in range(0, 251, 50):
    out.append(f'<text x="{x1(a):.1f}" y="{Y0 + 17}">{a}</text>')
for a in range(50, 70, 5):
    out.append(f'<text x="{x2(a):.1f}" y="{Y0 + 17}">{a}</text>')
for x in (225, 592):
    out.append(f'<text x="{x}" y="{Y0 + 38}">mass number A</text>')
out.append(f'<text x="225" y="14" font-weight="bold">whole chart</text>')
out.append(f'<text x="592" y="14" font-weight="bold">the maximum, enlarged</text>')
for x in (16, 432):
    out.append(f'<text transform="translate({x} 151) rotate(-90)">B/A (MeV)</text>')
out.append('</g><g text-anchor="end">')
for b in range(0, 10, 2):
    out.append(f'<text x="43" y="{y1(b) + 4:.1f}">{b}</text>')
for k in range(5):
    out.append(f'<text x="471" y="{y2(8.72 + 0.02 * k) + 4:.1f}">{8.72 + 0.02 * k:.2f}</text>')
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
