"""Three kinds of spectrum, and the effect of a redshift.

Left: a hot opaque source, a cooler cloud of gas in front of it, and three lines of sight. Right: computed
model spectra between 400 and 720 nm: Planck continuum at 5800 K; the same continuum crossing gas at
4500 K in LTE, whose optical depth is a sum of Gaussian lines (hydrogen Balmer lines and sodium D, widths
exaggerated); the emission of that gas alone, (1 - exp(-tau)) B(4500 K); the second spectrum at redshift 0.05.
Used by content/astrophysics/observational-foundations/astronomical-spectroscopy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/observational-foundations/continuum-absorption-emission.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 400
LINES = [(410.2, 0.8, "Hδ"), (434.0, 1.1, "Hγ"), (486.1, 1.6, "Hβ"), (589.3, 1.2, "Na"), (656.3, 2.5, "Hα")]
WIDTH, Z = 2.0, 0.05            # Gaussian width of the lines in nm (exaggerated), redshift
X0, X1, L0, L1 = 330, 680, 400, 720


def planck(lam, t):
    """Planck function per unit wavelength in arbitrary units; lam in nm."""
    return (500 / lam) ** 5 / (exp(1.43878e7 / (lam * t)) - 1) * 1e2


def tau(lam):
    return sum(d * exp(-((lam - l) / WIDTH) ** 2) for l, d, _ in LINES)


def absorbed(lam):
    return planck(lam, 5800) * exp(-tau(lam)) + emitted(lam)


def emitted(lam):
    return planck(lam, 4500) * (1 - exp(-tau(lam)))


def px(lam):
    return X0 + (lam - L0) / (L1 - L0) * (X1 - X0)


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


SCALE = 48 / planck(500, 5800)
ROWS = [(82, "A continuous", lambda l: planck(l, 5800), INK), (170, "B absorption", absorbed, RED),
        (250, "C emission", emitted, BLUE), (342, "B at redshift 0.05", lambda l: absorbed(l / (1 + Z)), RED)]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: source, cloud, three lines of sight ---
SX, SY = 60, 200
out.append(f'<circle cx="{SX}" cy="{SY}" r="38" fill="{OCHRE}" fill-opacity="0.55" stroke="{INK}"/>')
out.append(f'<ellipse cx="170" cy="236" rx="42" ry="66" fill="{BLUE}" fill-opacity="0.18" stroke="{BLUE}" '
           f'stroke-dasharray="4 3"/>')


def ray(x, y, x2, y2, color, name):
    n = ((x2 - x) ** 2 + (y2 - y) ** 2) ** 0.5
    ux, uy = (x2 - x) / n, (y2 - y) / n
    return (f'<path d="M{x} {y}L{x2} {y2}M{x2 - 9 * ux - 5 * uy:.1f} {y2 - 9 * uy + 5 * ux:.1f}L{x2} {y2}'
            f'L{x2 - 9 * ux + 5 * uy:.1f} {y2 - 9 * uy - 5 * ux:.1f}" fill="none" stroke="{color}" '
            f'stroke-width="2"/>' + text(x2 + 8, y2 + 5, name, color))


out += [ray(88, 172, 240, 100, INK, "A"), ray(98, 206, 256, 214, RED, "B"), ray(170, 276, 240, 330, BLUE, "C"),
        text(SX, 134, "hot, opaque", INK, "middle"), text(SX, 150, "source", INK, "middle"),
        text(150, 326, "cooler, thin gas", BLUE, "middle"), text(130, 24, "three lines of sight", INK, "middle")]

# --- Right: spectra ---
out.append(text((X0 + X1) / 2, 14, "brightness against wavelength", INK, "middle"))
for y, name, f, col in ROWS:
    lams = [L0 + 8 * i for i in range(41)]
    if "cont" not in name:
        s = 1 + Z if "red" in name else 1
        lams += [s * (l + WIDTH * u / 4) for l, _, _ in LINES for u in range(-10, 11, 2)]
    pts = " ".join(f"{px(l):.1f},{y - SCALE * f(l):.1f}" for l in sorted(lams) if L0 <= l <= L1)
    out.append(f'<path d="M{X0} {y}H{X1}" stroke="{INK}" stroke-opacity="0.5"/>')
    out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="1.8"/>')
    out.append(text(px(565 if "red" in name else 537.7), y - 7, name, col, "middle"))
for l, _, name in LINES[1:]:
    out.append(f'<path d="M{px(l):.1f} 106V276L{px(l * (1 + Z)):.1f} 290V292" fill="none" stroke="{INK}" '
               f'stroke-width="0.8" stroke-dasharray="2 3"/>')
    out.append(text(px(l), 102, name, INK, "middle"))
out.append(f'<path d="' + "".join(f"M{px(l):.0f} 342v5" for l in range(400, 721, 100)) + f'" stroke="{INK}"/>')
out += [text(px(l), 362, str(l), INK, "middle") for l in range(400, 701, 100)]
out += [text((X0 + X1) / 2, 384, "wavelength (nm)", INK, "middle"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print("line-centre depth at Halpha:", absorbed(656.3) / planck(656.3, 5800))
