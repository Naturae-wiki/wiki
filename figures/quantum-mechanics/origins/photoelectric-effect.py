"""Photoelectric effect: current against voltage, and stopping potential against frequency.

Left: schematic current-voltage curves for potassium (work function 2.29 eV), with the stopping
potentials computed from V_s = (h f - phi)/e; the shape of the rise is illustrative.
Right: V_s against f for caesium, potassium and tungsten (contact potentials removed).
Used by content/quantum-mechanics/origins/photoelectric-effect.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/origins/photoelectric-effect.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
H_E = 4.135667696e-15       # h/e in V s
C = 299792458.0
PHI_K = 2.29                # work function of potassium, eV
W, H = 700, 320
Y0 = 262


def vs(lam_nm, phi=PHI_K):
    return H_E * C / (lam_nm * 1e-9) - phi


def xv(v):                  # left plot: voltage -> pixel column
    return 40 + (v + 1.2) / 3.2 * 270


def yi(i):                  # left plot: current (full intensity = 1) -> pixel row
    return Y0 - i * 170


def current(v, stop, sat):
    """Illustrative curve: zero below -stop, smooth rise, saturation at positive voltage."""
    if v <= -stop:
        return 0.0
    u = min((v + stop) / (stop + 0.45), 1.0)
    return sat * (1 - (1 - u) ** 2) * u ** 0.4


def xf(f):                  # right plot: frequency in 1e14 Hz -> pixel column
    return 396 + f / 14 * 280


def ys(v):                  # right plot: stopping potential -> pixel row
    return Y0 - v / 4.0 * 222


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<g fill="none">']
# --- Left ---
out.append(f'<path d="M36 {Y0}H314M{xv(0):.1f} {Y0}V40" stroke="{INK}"/>')
out.append('<path d="' + "".join(f"M{xv(v):.1f} {Y0}v4" for v in (-1, 0, 1, 2)) + f'" stroke="{INK}"/>')
V4, V5 = vs(400), vs(500)
for stop, sat, col, dash in ((V4, 1.0, BLUE, ""), (V4, 0.5, BLUE, "8 4"), (V5, 0.72, GREEN, "2 3")):
    pts = " ".join(f"{xv(v):.1f},{yi(current(v, stop, sat)):.1f}"
                   for v in [-stop + k * (2 + stop) / 70 for k in range(71)])
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{col}" stroke-width="2"{d}/>')
# --- Right ---
out.append(f'<path d="M{xf(0):.1f} 34V{Y0}H{xf(14):.1f}" stroke="{INK}"/>')
out.append('<path d="' + "".join(f"M{xf(f):.1f} {Y0}v4" for f in range(0, 15, 2))
           + "".join(f"M{xf(0):.1f} {ys(v):.1f}h-4" for v in range(5)) + f'" stroke="{INK}"/>')
METALS = (("caesium", 1.95, RED, ""), ("potassium", PHI_K, BLUE, "8 4"), ("tungsten", 4.5, GREEN, "2 3"))
for name, phi, col, dash in METALS:
    f0 = phi / H_E / 1e14
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{xf(f0):.1f} {Y0}L{xf(13.8):.1f} {ys(H_E * 13.8e14 - phi):.1f}" '
               f'stroke="{col}" stroke-width="2"{d}/>')
out.append("</g>")
for lam in (400, 500):
    out.append(f'<circle cx="{xf(C / lam / 1e-9 / 1e14):.1f}" cy="{ys(vs(lam)):.1f}" r="4.5" fill="{BLUE}"/>')
# --- Text ---
out.append('<g text-anchor="middle">')
for v in (-1, 0, 1, 2):
    out.append(f'<text x="{xv(v):.1f}" y="{Y0 + 17}">{str(v).replace("-", "−")}</text>')
out.append(f'<text x="175" y="{Y0 + 38}">voltage V (V)</text>')
out.append(f'<text x="{xv(0):.1f}" y="32">current</text>')
for f in range(0, 15, 2):
    out.append(f'<text x="{xf(f):.1f}" y="{Y0 + 17}">{f}</text>')
out.append(f'<text x="{xf(7):.1f}" y="{Y0 + 38}">frequency f (10¹⁴ Hz)</text>')
out.append(f'<text transform="translate(366 150) rotate(-90)">stopping potential Vₛ (V)</text>')
out.append("</g>")
for v in range(5):
    out.append(f'<text x="{xf(0) - 8:.1f}" y="{ys(v) + 4:.1f}" text-anchor="end">{v}</text>')
out.append(f'<text x="312" y="{yi(1) - 8:.0f}" text-anchor="end" fill="{BLUE}">400 nm, full intensity</text>')
out.append(f'<text x="312" y="{yi(0.72) - 8:.0f}" text-anchor="end" fill="{GREEN}">500 nm</text>')
out.append(f'<text x="312" y="{yi(0.5) + 18:.0f}" text-anchor="end" fill="{BLUE}">400 nm, half intensity</text>')
out.append(f'<path d="M{xv(-V4):.1f} 206V{Y0 - 3}M{xv(-V5):.1f} 100V{Y0 - 3}" stroke="{INK}" stroke-width=".8" '
           'stroke-dasharray="1 2"/>')
out.append(f'<text x="26" y="200">−{V4:.2f} V</text>')
out.append(f'<text x="{xv(-V5) + 2:.0f}" y="94" text-anchor="end">−{V5:.2f} V</text>')
out.append(f'<text x="{xf(0.5):.0f}" y="46">slope of all lines: h/e</text>')
for k, (name, phi, col, dash) in enumerate(METALS):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{xf(0.5):.0f} {64 + 18 * k}h30" stroke="{col}" stroke-width="2"{d}/>'
               f'<text x="{xf(0.5) + 38:.0f}" y="{68 + 18 * k}" fill="{col}">{name}, φ = {phi:g} eV</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
