"""Field and charge collected in a cylindrical gas counter (P-10 gas at 1 atm).

Left: field E(r) = V / (r ln(b/a)) at 1500 V for a wire of radius a = 25 um in a tube of radius
b = 1 cm; the avalanche grows only where E exceeds 48 kV/cm. Right: electrons collected
against voltage for events of 100 and 100 000 primary pairs. The gain is Diethorn's formula; the
recombination loss at low voltage and the common ceiling of 1e9 electrons (Geiger discharge) are
simple illustrative models.
Used by content/experimental-methods/detectors-and-accelerators/gaseous-detectors.md.
"""

from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def text(x, y, s, anchor="middle", color=INK, size=13, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x1, y1, x2, y2, color=INK, width=1.5, head=8):
    a = atan2(y2 - y1, x2 - x1)
    path(f"M{x1:.1f} {y1:.1f}L{x2 - head * 0.7 * cos(a):.1f} {y2 - head * 0.7 * sin(a):.1f}", color, width)
    p = [(x2 - head * cos(a + s), y2 - head * sin(a + s)) for s in (0.4, -0.4)]
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {p[0][0]:.1f},{p[0][1]:.1f} '
               f'{p[1][0]:.1f},{p[1][1]:.1f}" fill="{color}"/>')


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(out) + "\n</svg>\n", encoding="utf-8")


A, B, K, DV = 25e-4, 1.0, 4.8e4, 23.6     # cm, cm, V/cm, V
L = log(B / A)
V_T = K * A * L                            # threshold of multiplication
Y0, Y1 = 275, 50


def gain(v):
    return exp(log(2) / DV * v / L * log(v / V_T)) if v > V_T else 1.0


# --- left: field against radius, log-log ---
def lx(r):
    return 62 + log10(r / 20e-4) / log10(1.0 / 20e-4) * 208


def ly(e):
    return Y0 - log10(e / 100) / log10(2000) * (Y0 - Y1)


V = 1500
rc = V / (K * L)
out.append(f'<rect x="{lx(A):.1f}" y="{Y1}" width="{lx(rc) - lx(A):.1f}" height="{Y0 - Y1}" '
           f'fill="{RED}" fill-opacity="0.15"/>')
path(f"M62 {Y1}V{Y0}H270")
for r, s in ((25e-4, "0.025"), (0.01, "0.1"), (0.1, "1"), (1.0, "10")):
    path(f"M{lx(r):.1f} {Y0}v5")
    text(lx(r), Y0 + 19, s)
for k in (2, 3, 4, 5):
    path(f"M62 {ly(10**k):.1f}h-5")
    text(53, ly(10**k) + 4, ("0.1", "1", "10", "100")[k - 2], "end")
curve([(lx(A), ly(V / A / L)), (lx(B), ly(V / B / L))], BLUE, 2.5)
path(f"M62 {ly(K):.1f}H270", RED, 1.3, "6 4")
text(268, ly(K) - 6, "48 kV/cm", "end", RED)
text(112, 225, "avalanche", "start", RED)
text(112, 241, "only here", "start", RED)
arrow(110, 230, lx(rc) - 8, 230, RED)
text(166, Y0 + 40, "distance from axis r (mm)")
vtext(16, (Y0 + Y1) / 2, "field E (kV/cm)")
text(166, 20, "field in the counter at 1500 V")


# --- right: charge against voltage ---
def rx(v):
    return 372 + v / 3000 * 264


def ry(q):
    return Y0 - log10(q) / 10 * (Y0 - Y1)


path(f"M372 {Y1}V{Y0}H636")
for v in (0, 1000, 2000, 3000):
    path(f"M{rx(v):.1f} {Y0}v5")
    text(rx(v), Y0 + 19, str(v))
for k in (0, 2, 4, 6, 8, 10):
    path(f"M372 {ry(10**k):.1f}h-5")
    text(363, ry(10**k) + 4, "10" + "⁰¹²³⁴⁵⁶⁷⁸⁹"[k] if k < 10 else "10¹⁰", "end")
for n, color, dash in ((1e5, RED, ""), (1e2, BLUE, "7 4")):
    pts = []
    for i in range(1, 61):
        v = 50 * i
        q = n * (1 - exp(-v / 80)) * gain(v)
        pts.append((rx(v), ry(1 / (1 / q + 1e-9))))
    curve(pts, color, 2.2, dash)
for v in (200, V_T, 1900, 2650):
    path(f"M{rx(v):.1f} {Y1}V{Y0}", INK, 0.8, "2 4")
for v, s in ((460, "1"), (1310, "2"), (2275, "3"), (2825, "4")):
    text(rx(v), Y1 - 5, s, extra=' font-weight="bold"')
text(rx(800), ry(10**4.45), "10⁵ pairs", "start", RED)
text(rx(1000), ry(10**1.7), "100 pairs", "start", BLUE)
text(504, Y0 + 40, "voltage V (V)")
vtext(326, (Y0 + Y1) / 2, "electrons collected")
text(504, 20, "charge per event")
save(660, 325)
