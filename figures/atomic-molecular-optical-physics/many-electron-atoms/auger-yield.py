"""The Auger process and its competition with X-ray emission.

Left: the two ways in which a K vacancy of neon can decay: K-L2,3 photon (allowed but rare) and
K-L2,3-L2,3 Auger electron. Right: fraction of K vacancies that decay by a photon (fluorescence
yield) and by an Auger electron against Z; points from the public-domain XrayDB tables, curves
Z^4/(Z^4 + Z0^4) and its complement with Z0 = 31.3.
Used by content/atomic-molecular-optical-physics/many-electron-atoms/auger-effect.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/many-electron-atoms/auger-yield.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
YIELD = {10: 0.016, 12: 0.026, 14: 0.043, 16: 0.071, 18: 0.109, 20: 0.147, 22: 0.218, 24:
         0.286, 26: 0.351, 28: 0.412, 30: 0.469, 32: 0.523, 34: 0.574, 36: 0.621, 38: 0.665,
         40: 0.705, 42: 0.742, 44: 0.776, 46: 0.807, 48: 0.836, 50: 0.861, 52: 0.883, 54:
         0.903, 56: 0.920, 58: 0.935, 60: 0.947}
Z0 = 31.3
W, H, TOP, BOT = 700, 330, 40, 280


def x(z):
    return 396 + z / 62 * 290


def y(p):
    return BOT - p * (BOT - TOP)


def model(z):
    return z ** 4 / (z ** 4 + Z0 ** 4)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def marker(name, colour):
    return (f'<marker id="{name}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" '
            f'markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="{colour}"/></marker>')


out.append(f'<defs>{marker("r", RED)}{marker("b", BLUE)}</defs>')
YK, Y1, Y2, YV = 258, 150, 118, 80


def scheme(x0, holes):
    """Shell lines with electrons (dots) and vacancies (open circles)."""
    s = f'<path d="M{x0} {YK}h120M{x0} {Y1}h120M{x0} {Y2}h120" stroke="{INK}"/>'
    s += f'<path d="M{x0} {YV}h120" stroke="{INK}" stroke-dasharray="2 4"/>'
    for yy, n in ((YK, 2), (Y1, 2), (Y2, 6)):
        for k in range(n):
            cx = x0 + 60 + (k - (n - 1) / 2) * (54 if yy == Y1 else 18)
            empty = (yy, k) in holes
            s += (f'<circle cx="{cx:g}" cy="{yy}" r="4.5" stroke="{INK}" '
                  f'fill="{"white" if empty else INK}"'
                  f'{" stroke-dasharray=" + chr(34) + "2 2" + chr(34) if empty and yy == YK else ""}/>')
    return s


for x0, name in ((42, "X-ray photon"), (204, "Auger electron")):
    holes = {(YK, 1), (Y2, 3)} | ({(Y2, 4)} if x0 > 100 else set())
    out.append(scheme(x0, holes))
    out.append(f'<text x="{x0 + 60}" y="20" text-anchor="middle">{name}</text>')
    cx = x0 + 69
    out.append(f'<path d="M{cx} {Y2 + 7}V{YK - 7}" stroke="{RED}" stroke-width="1.8" '
               f'marker-end="url(#r)"/>')
wave = "M118 205" + "q4 -7 8 0q4 7 8 0" * 3
out.append(f'<path d="{wave}l6 0" fill="none" stroke="{BLUE}" stroke-width="1.8" '
           f'marker-end="url(#b)"/><text x="132" y="228" fill="{BLUE}">photon</text>')
out.append(f'<path d="M291 {Y2 - 7}V44" stroke="{BLUE}" stroke-width="1.8" '
           f'marker-end="url(#b)"/>')
for yy, s in ((YK, "K"), (Y1, "L₁"), (Y2, "L₂,₃")):
    out.append(f'<text x="6" y="{yy + 4}">{s}</text>')
out.append(f'<text x="42" y="{YV - 6}" font-size="11">ionization limit</text>')
out.append(f'<circle cx="16" cy="306" r="4.5" fill="{INK}"/><text x="26" y="310">electron</text>'
           f'<circle cx="96" cy="306" r="4.5" fill="white" stroke="{INK}" stroke-dasharray="2 2"/>'
           f'<text x="106" y="310">initial vacancy</text>'
           f'<circle cx="216" cy="306" r="4.5" fill="white" stroke="{INK}"/>'
           f'<text x="226" y="310">final vacancy</text>')

ticks = "".join(f"M{x(z):.1f} {BOT}v4" for z in range(0, 61, 10))
ticks += "".join(f"M{x(0):.1f} {y(p / 4):.1f}h-4" for p in range(5))
out.append(f'<path d="M{x(0):.1f} {TOP}V{BOT}H{x(62):.1f}{ticks}" fill="none" stroke="{INK}"/>')
for z in range(0, 61, 10):
    out.append(f'<text x="{x(z):.1f}" y="{BOT + 18}" text-anchor="middle">{z}</text>')
for p in range(5):
    out.append(f'<text x="{x(0) - 7:.1f}" y="{y(p / 4) + 4:.1f}" text-anchor="end">'
               f'{25 * p}</text>')
out.append(f'<text x="364" y="20">K vacancies (%)</text>'
           f'<text x="{x(31):.1f}" y="{H - 10}" text-anchor="middle">atomic number Z</text>')
for f, c, dash in ((model, BLUE, ""), (lambda z: 1 - model(z), RED, ' stroke-dasharray="6 3"')):
    pts = "L".join(f"{x(z):.1f} {y(f(z)):.1f}" for z in range(0, 62, 2))
    out.append(f'<path d="M{pts}" fill="none" stroke="{c}" stroke-width="1.5"{dash}/>')
sq = ""
for z, w in YIELD.items():
    out.append(f'<circle cx="{x(z):.1f}" cy="{y(w):.1f}" r="2.8" fill="{BLUE}"/>')
    sq += f"M{x(z) - 2.6:.1f} {y(1 - w) - 2.6:.1f}h5.2v5.2h-5.2z"
out.append(f'<path d="{sq}" fill="{RED}"/>'
           f'<text x="{x(8):.1f}" y="{y(0.86):.1f}" fill="{RED}">Auger</text>'
           f'<text x="{x(47):.1f}" y="{y(0.66):.1f}" fill="{BLUE}">X-ray</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
