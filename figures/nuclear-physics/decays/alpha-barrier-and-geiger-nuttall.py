"""Alpha decay: the barrier of uranium-238 and half-lives from Gamow's formula.

Left: potential energy of an alpha particle and a thorium-234 nucleus. Outside the contact radius
R = 1.2 (A_d^(1/3) + 4^(1/3)) fm it is the Coulomb energy; the depth of the well is schematic.
Right: log10 of the half-life against Z_d / sqrt(Q) for the eight alpha emitters of the uranium-238
chain, measured and computed as ln 2 / (f P), P = exp(-2G), f = v / 2R.
Q values come from the atomic masses (AME2020), in u, listed below.
Used by content/nuclear-physics/decays/alpha-decay.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/nuclear-physics/decays/alpha-barrier-and-geiger-nuttall.py
"""
from math import acos, exp, log, log10, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
U, M_ALPHA = 931.494104, 4.002603254   # MeV per u, mass of helium-4 in u
HBARC, KE2, C = 197.32698, 1.4399645, 2.99792458e23  # MeV fm, MeV fm, fm/s
YEAR = 3.15576e7
# parent, Z and A of the daughter, masses of parent and daughter in u, measured half-life in s
DATA = [("²³⁸U", 90, 234, 238.050786937, 234.043599801, 4.463e9 * YEAR),
        ("²³⁴U", 90, 230, 234.040950296, 230.033132267, 2.455e5 * YEAR),
        ("²³⁰Th", 88, 226, 230.033132267, 226.025408186, 7.54e4 * YEAR),
        ("²²⁶Ra", 86, 222, 226.025408186, 222.017576017, 1600 * YEAR),
        ("²²²Rn", 84, 218, 222.017576017, 218.008971234, 3.8215 * 86400),
        ("²¹⁸Po", 82, 214, 218.008971234, 213.999803521, 3.097 * 60),
        ("²¹⁴Po", 82, 210, 213.995201287, 209.984188381, 163.5e-6),
        ("²¹⁰Po", 82, 206, 209.982873686, 205.97446521, 138.376 * 86400)]


def gamow(z, a, mp, md):
    """Q in MeV, contact radius and outer turning point in fm, half-life in s."""
    q = (mp - md - M_ALPHA) * U
    mu = md * M_ALPHA / (md + M_ALPHA) * U
    r = 1.2 * (a ** (1 / 3) + 4 ** (1 / 3))
    b = 2 * z * KE2 / q
    x = r / b
    two_g = 2 * b * sqrt(2 * mu * q) / HBARC * (acos(sqrt(x)) - sqrt(x * (1 - x)))
    return q, r, b, log(2) * 2 * r / (sqrt(2 * q / mu) * C) * exp(two_g)


W, H, Y0, Y1 = 700, 330, 275, 30
px = lambda r: 50 + r / 80 * 270
py = lambda v: Y0 - (v + 10) / 42 * (Y0 - Y1)
gx = lambda x: 420 + (x - 28) / 17 * 265
gy = lambda t: Y0 - (t + 6) / 26 * (Y0 - Y1)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
q, r, b, _ = gamow(*DATA[0][1:5])
v = lambda s: 2 * 90 * KE2 / s
pts = [r + (b - r) * i / 40 for i in range(41)]
o.append(f'<path d="M{px(r):.1f} {py(q):.1f}' + "".join(f"L{px(s):.1f} {py(v(s)):.1f}" for s in pts)
         + f'Z" fill="{RED}" fill-opacity=".15"/>')
tail = "".join(f"L{px(s):.1f} {py(v(s)):.1f}" for s in pts + [65, 70, 75, 80])
o.append(f'<g fill="none" stroke="{INK}"><path d="M50 {Y1}V{Y0}H320M420 {Y1}V{Y0}H685"/>'
         f'<path d="M50 {py(-7):.1f}H{px(r):.1f}V{py(v(r)):.1f}{tail}" stroke-width="2"/>'
         f'<path d="M50 {py(0):.1f}H320" stroke-width=".6"/>'
         f'<path d="M50 {py(q):.1f}H320" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
o.append('<path d="' + "".join(f"M{px(k):.1f} {Y0}v4" for k in range(0, 81, 20))
         + "".join(f"M50 {py(k):.1f}h-4" for k in (-10, 0, 10, 20, 30))
         + "".join(f"M{gx(k):.1f} {Y0}v4" for k in range(28, 46, 4))
         + "".join(f"M420 {gy(k):.1f}h-4" for k in range(-5, 21, 5)) + '"/></g>')
o.append('<g text-anchor="middle">')
o += [f'<text x="{px(k):.1f}" y="{Y0 + 18}">{k}</text>' for k in range(0, 81, 20)]
o += [f'<text x="{gx(k):.1f}" y="{Y0 + 18}">{k}</text>' for k in range(28, 46, 4)]
o.append(f'<text x="185" y="{Y0 + 40}">distance r (fm)</text>'
         f'<text x="552" y="{Y0 + 40}">Z of daughter / √'
         f'Q (Q in MeV)</text>'
         f'<text transform="translate(14 152) rotate(-90)">potential energy (MeV)</text>'
         f'<text transform="translate(382 152) rotate(-90)">log₁₀ (half-life in seconds)</text>'
         '<text x="185" y="16">²³⁸U: alpha particle + ²³⁴Th</text>'
         '<text x="552" y="16">alpha emitters of the ²³⁸U chain</text></g>')
o.append('<g text-anchor="end">')
o += [f'<text x="43" y="{py(k) + 4:.1f}">{str(k).replace("-", "−")}</text>' for k in (-10, 0, 10, 20, 30)]
o += [f'<text x="413" y="{gy(k) + 4:.1f}">{str(k).replace("-", "−")}</text>' for k in range(-5, 21, 5)]
o.append("</g>")
o.append(f'<text x="{px(r) + 8:.1f}" y="{py(v(r)) + 4:.1f}">top {v(r):.1f} MeV at R'
         f' = {r:.1f} fm</text>'
         f'<text x="{px(24):.1f}" y="{py(13.5):.1f}">Coulomb energy</text>'
         f'<text x="{px(15):.1f}" y="{py(6.3):.1f}" fill="{RED}">barrier</text>'
         f'<text x="{px(47):.1f}" y="{py(6.6):.1f}" fill="{BLUE}">Q = {q:.2f} MeV</text>'
         f'<text x="{px(47):.1f}" y="{py(-3.6):.1f}">b = {b:.1f} fm</text>'
         f'<path d="M{px(b):.1f} {py(q):.1f}V{py(-1.8):.1f}" stroke="{INK}" stroke-dasharray="2 2"/>'
         f'<text x="{px(r) + 6:.1f}" y="{py(-6):.1f}">well</text>')
for name, z, a, mp, md, t in DATA:
    q, *_, calc = gamow(z, a, mp, md)
    x, ym, yc = gx(z / sqrt(q)), gy(log10(t)), gy(log10(calc))
    o.append(f'<path d="M{x:.1f} {ym:.1f}V{yc:.1f}" stroke="{INK}" stroke-width=".8"/>'
             f'<rect x="{x - 5.5:.1f}" y="{yc - 5.5:.1f}" width="11" height="11" fill="none" stroke="{RED}" stroke-width="1.5"/>'
             f'<circle cx="{x:.1f}" cy="{ym:.1f}" r="3.5" fill="{BLUE}"/>')
    left = name in ("²¹⁰Po", "²³⁴U", "²²⁶Ra", "²¹⁸Po", "²³⁸U")
    dy = {"²²²Rn": 12, "²³⁴U": -8, "²³⁰Th": 14}.get(name, 4)
    o.append(f'<text x="{x - 10 if left else x + 10:.1f}" y="{(ym if left else yc) + dy:.1f}"'
             f'{" text-anchor=" + chr(34) + "end" + chr(34) if left else ""}>{name}</text>')
o.append(f'<circle cx="440" cy="44" r="3.5" fill="{BLUE}"/><text x="452" y="48">measured</text>'
         f'<rect x="434.500" y="56.500" width="11" height="11" fill="none" stroke="{RED}" stroke-width="1.5"/>'
         '<text x="452" y="66">Gamow formula</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
