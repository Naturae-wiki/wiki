"""Optical dispersion: measured glasses, and the typical shape of the index near a resonance.

Left: refractive index n (solid) and group index n_g = n - lambda dn/dlambda (dashed) of BK7
glass and fused silica, from their three-term Sellmeier equations.
Right: a model substance with one absorption line at angular frequency w0: n - 1 (solid) and the
extinction coefficient kappa (dashed) from (n + i kappa)^2 = 1 + A w0^2 / (w0^2 - w^2 - i g w)
with A = 0.05 and g = 0.08 w0. The band where n falls with frequency is shaded.
Used by content/optics/optics-of-media/optical-dispersion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/optics-of-media/dispersion-curves.py
"""
from cmath import sqrt as csqrt
from math import sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
BK7 = [(1.03961212, 6.00069867e-3), (0.231792344, 2.00179144e-2), (1.01046945, 103.560653)]
SILICA = [(0.6961663, 0.004679148), (0.4079426, 0.01351206), (0.8974794, 97.934)]


def text(x, y, s, anchor="start", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def index(glass, lam):
    """Refractive index at the vacuum wavelength lam in micrometres."""
    return sqrt(1 + sum(b * lam ** 2 / (lam ** 2 - c) for b, c in glass))


def group(glass, lam, h=1e-4):
    return index(glass, lam) - lam * (index(glass, lam + h) - index(glass, lam - h)) / (2 * h)


def model(w):
    """n - 1 and kappa of the one-line model, w in units of w0."""
    z = csqrt(1 + 0.05 / (1 - w * w - 0.08j * w))
    return z.real - 1, z.imag


def curve(points, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{pts}" stroke="{color}" stroke-width="2" fill="none"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
Y0, Y1 = 268, 34

# --- Left: glasses ---
X0, X1 = 62, 314


def px(lam):
    return X0 + (lam - 0.35) / 1.35 * (X1 - X0)


def py(n):
    return Y0 - (n - 1.42) / 0.2 * (Y0 - Y1)


out.append(f'<rect x="{px(0.4):.1f}" y="{Y1}" width="{px(0.7) - px(0.4):.1f}" height="{Y0 - Y1}" '
           f'fill="{INK}" fill-opacity="0.07"/>')
ticks = "".join(f"M{px(v):.1f} {Y0}v4" for v in (0.5, 1, 1.5))
ticks += "".join(f"M{X0} {py(v):.1f}h-4" for v in (1.45, 1.5, 1.55, 1.6))
out.append(f'<path d="M{X0} {Y1 - 6}V{Y0}H{X1}{ticks}" stroke="{INK}" fill="none"/>')
lams = [0.36 + i * 0.0223 for i in range(61)]
for glass, color in [(BK7, RED), (SILICA, BLUE)]:
    out.append(curve([(px(v), py(index(glass, v))) for v in lams], color))
    out.append(curve([(px(v), py(group(glass, v))) for v in lams], color, "7 4"))
out.append(text(px(1.02), py(1.541), "BK7 glass", "start", RED))
out.append(text(px(1.02), py(1.474), "fused silica", "start", BLUE))
out.append(text(px(0.55), Y1 - 8, "visible", "middle"))
for v in (0.5, 1, 1.5):
    out.append(text(px(v), Y0 + 19, f"{v:.1f}", "middle"))
for v in (1.45, 1.5, 1.55, 1.6):
    out.append(text(X0 - 8, py(v) + 4.5, f"{v:.2f}", "end"))
out.append(text((X0 + X1) / 2, Y0 + 42, "vacuum wavelength (µm)", "middle"))
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">'
           'index</text>')
out.append(f'<path d="M200 46h26" stroke="{INK}" stroke-width="2"/>'
           f'<path d="M200 66h26" stroke="{INK}" stroke-width="2" stroke-dasharray="7 4"/>')
out.append(text(232, 50, "phase index"))
out.append(text(232, 70, "group index"))

# --- Right: resonance ---
RX0, RX1 = 400, 644


def rx(w):
    return RX0 + (w - 0.5) * (RX1 - RX0)


def ry(v):
    return Y0 - (v + 0.2) / 0.55 * (Y0 - Y1)


ws = [0.5 + i / 150 for i in range(151)]
fine = [0.5 + i / 5000 for i in range(5001)]
top = max(fine, key=lambda w: model(w)[0])
bottom = min(fine, key=lambda w: model(w)[0])
out.append(f'<rect x="{rx(top):.1f}" y="{Y1}" width="{rx(bottom) - rx(top):.1f}" '
           f'height="{Y0 - Y1}" fill="{INK}" fill-opacity="0.1"/>')
ticks = "".join(f"M{rx(v):.1f} {Y0}v4" for v in (0.5, 1, 1.5))
ticks += "".join(f"M{RX0} {ry(v):.1f}h-4" for v in (-0.2, 0, 0.2))
out.append(f'<path d="M{RX0} {Y1 - 6}V{Y0}H{RX1}{ticks}" stroke="{INK}" fill="none"/>')
out.append(f'<path d="M{RX0} {ry(0):.1f}H{RX1}" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(curve([(rx(w), ry(model(w)[0])) for w in ws], RED))
out.append(curve([(rx(w), ry(model(w)[1])) for w in ws], BLUE, "7 4"))
out.append(text(rx(0.56), ry(0.085), "n − 1", "start", RED))
out.append(text(rx(1.1), ry(0.2), "absorption κ", "start", BLUE))
out.append(text(rx(1), Y1 - 8, "anomalous", "middle"))
for v in (0.5, 1, 1.5):
    out.append(text(rx(v), Y0 + 19, f"{v:.1f}", "middle"))
for v in (-0.2, 0, 0.2):
    out.append(text(RX0 - 8, ry(v) + 4.5, f"{v:g}".replace("-", "−"), "end"))
out.append(text((RX0 + RX1) / 2, Y0 + 42, "frequency / line frequency", "middle"))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
