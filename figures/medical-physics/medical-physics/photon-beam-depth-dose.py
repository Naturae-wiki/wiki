"""Depth dose of megavoltage photon beams in water, in a simple model, and two opposed beams.

Model: beyond the depth of maximum dose d_max the dose falls as exp(-mu (d - d_max)) times the
inverse-square factor ((f + d_max)/(f + d))^2, with source-to-surface distance f = 100 cm and mu
the narrow-beam attenuation coefficient of water at the mean photon energy (about a third of the
nominal energy): 0.04942 /cm at 2 MeV for 6 MV and 0.03969 /cm at 3 MeV for 10 MV (NIST tables).
The build-up, before d_max, is drawn schematically with an extra factor 1 - exp(-d/lam), lam chosen
so the maximum falls at d_max = 1.5 cm (6 MV) and 2.3 cm (10 MV). Scatter is ignored.
Left: percentage depth dose of each beam. Right: two opposed 6 MV beams through a body 20 cm
thick; each beam alone (dashed, dotted) and their sum (solid), normalised to the midline.
Used by content/medical-physics/medical-physics/photon-radiotherapy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/medical-physics/medical-physics/photon-beam-depth-dose.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
F = 100.0                                           # cm, source-to-surface distance
BEAMS = {"6 MV": (0.04942, 1.5), "10 MV": (0.03969, 2.3)}  # mu (1/cm), d_max (cm)
THICK = 20.0                                        # cm, body thickness for opposed beams


def lam_for(mu, dmax):
    """Build-up length that puts the maximum of the model curve at dmax (bisection)."""
    lo, hi = 0.01, 5.0
    for _ in range(80):
        lam = (lo + hi) / 2
        e = exp(-dmax / lam)
        slope = e / lam / (1 - e) - mu - 2 / (F + dmax)   # d(ln D)/dd at dmax
        lo, hi = (lo, lam) if slope > 0 else (lam, hi)
    return lam


def dose(d, mu, dmax):
    """Relative dose at depth d, 1 at dmax: the model beyond dmax, schematic build-up before."""
    if d >= dmax:
        return exp(-mu * (d - dmax)) * ((F + dmax) / (F + d)) ** 2
    lam = lam_for(mu, dmax)
    shape = lambda x: (1 - exp(-x / lam)) * exp(-mu * x) / (F + x) ** 2
    return shape(d) / shape(dmax)


W, H = 680, 300
Y0, Y1 = 250, 30
L0, L1 = 62, 300          # left panel columns
R0, R1 = 400, 640         # right panel columns


def lx(d):
    return round(L0 + d / 25 * (L1 - L0))


def ly(p):
    return round(Y0 - p / 110 * (Y0 - Y1))


def rx(d):
    return round(R0 + d / THICK * (R1 - R0))


def ry(p):
    return round(Y0 - p / 160 * (Y0 - Y1))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
out.append(f'<path d="M{L0} {Y1}V{Y0}H{L1}M{R0} {Y1}V{Y0}H{R1}"/>')
tk = "".join(f"M{lx(d)} {Y0}v4" for d in range(0, 26, 5))
tk += "".join(f"M{L0} {ly(p)}h-4" for p in range(0, 101, 20))
tk += "".join(f"M{rx(d)} {Y0}v4" for d in range(0, 21, 5))
tk += "".join(f"M{R0} {ry(p)}h-4" for p in range(0, 161, 40))
out.append(f'<path d="{tk}"/>')

styles = {"6 MV": (BLUE, ""), "10 MV": (RED, ' stroke-dasharray="6 3"')}
for name, (mu, dmax) in BEAMS.items():
    col, dash = styles[name]
    pts = " ".join(f"{lx(k / 10)},{ly(100 * dose(k / 10, mu, dmax))}" for k in range(0, 251, 2))
    out.append(f'<polyline points="{pts}" stroke="{col}" stroke-width="2"{dash}/>')
    out.append(f'<path d="M{lx(dmax)} {ly(100)}V{Y0}" stroke="{col}" stroke-dasharray="2 3"/>')

mu, dmax = BEAMS["6 MV"]
mid = 2 * dose(THICK / 2, mu, dmax)
xs = [k / 10 for k in range(0, 201, 2)]
a = " ".join(f"{rx(d)},{ry(100 * dose(d, mu, dmax) / mid)}" for d in xs)
b = " ".join(f"{rx(d)},{ry(100 * dose(THICK - d, mu, dmax) / mid)}" for d in xs)
s = " ".join(f"{rx(d)},{ry(100 * (dose(d, mu, dmax) + dose(THICK - d, mu, dmax)) / mid)}"
             for d in xs)
out.append(f'<polyline points="{a}" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="6 3"/>')
out.append(f'<polyline points="{b}" stroke="{GREEN}" stroke-width="1.5" stroke-dasharray="2 3"/>')
out.append(f'<polyline points="{s}" stroke="{INK}" stroke-width="2.5"/>')
out.append(f'<path d="M{R0} {ry(100)}H{R1}" stroke="{INK}" stroke-width="0.6"/>')
# beam arrows
out.append(f'<path d="M{R0 - 2} {Y1 + 6}h24m-6 -4l6 4l-6 4" stroke="{BLUE}" stroke-width="1.5"/>')
out.append(f'<path d="M{R1 + 2} {Y1 + 6}h-24m6 -4l-6 4l6 4" stroke="{GREEN}" stroke-width="1.5"/>')
out.append(f'<path d="M{L1 - 120} {Y1 + 10}h26" stroke="{BLUE}" stroke-width="2"/>'
           f'<path d="M{L1 - 120} {Y1 + 28}h26" stroke="{RED}" stroke-width="2" '
           f'stroke-dasharray="6 3"/>')
out.append("</g>")

out.append('<g text-anchor="middle">')
for d in range(0, 26, 5):
    out.append(f'<text x="{lx(d)}" y="{Y0 + 17}">{d}</text>')
for d in range(0, 21, 5):
    out.append(f'<text x="{rx(d)}" y="{Y0 + 17}">{d}</text>')
out.append(f'<text x="{(L0 + L1) // 2}" y="{Y0 + 38}">depth in water (cm)</text>')
out.append(f'<text x="{(R0 + R1) // 2}" y="{Y0 + 38}">position across the body (cm)</text>')
out.append(f'<text transform="translate(18 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'dose, % of maximum</text>')
out.append(f'<text transform="translate({R0 - 42} {(Y0 + Y1) // 2}) rotate(-90)">'
           f'dose, % of midline</text>')
out.append(f'<text x="{(R0 + R1) // 2}" y="{Y1 + 10}" font-size="11">two opposed 6 MV beams</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for p in range(0, 101, 20):
    out.append(f'<text x="{L0 - 7}" y="{ly(p) + 4}">{p}</text>')
for p in range(0, 161, 40):
    out.append(f'<text x="{R0 - 7}" y="{ry(p) + 4}">{p}</text>')
out.append("</g>")
out.append(f'<text x="{L1 - 88}" y="{Y1 + 14}" font-size="11">6 MV</text>')
out.append(f'<text x="{L1 - 88}" y="{Y1 + 32}" font-size="11">10 MV</text>')
out.append(f'<text x="{lx(2.6)}" y="{ly(12)}" font-size="11">build-up</text>')
out.append(f'<text x="{lx(2.6)}" y="{ly(4)}" font-size="11">(schematic)</text>')
out.append(f'<text x="{rx(10)}" y="{ry(100) - 8}" font-size="11" text-anchor="middle">sum</text>')
out.append(f'<text x="{rx(0.5)}" y="{ry(5)}" font-size="11" fill="{BLUE}">left beam</text>')
out.append(f'<text x="{rx(19.5)}" y="{ry(5)}" font-size="11" fill="{GREEN}" '
           f'text-anchor="end">right beam</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print("PDD(10 cm): " + ", ".join(f"{n} {100 * dose(10, *v):.1f}%" for n, v in BEAMS.items()))
print(f"opposed pair: max/midline {max(dose(d, mu, dmax) + dose(THICK - d, mu, dmax) for d in xs) / mid:.3f}")
