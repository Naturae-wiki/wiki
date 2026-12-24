"""The magnitude scale: flux against apparent visual magnitude, m = -2.5 log10(F / F0).

On a logarithmic flux axis the relation is a straight line of slope -0.4 decades per magnitude.
The markers are familiar objects placed at their apparent magnitudes; the step shows that five
magnitudes are a factor of 100 in flux. The magnitude axis runs "backwards", as on every
astronomical diagram: brighter objects are to the left and have smaller magnitudes.
Used by content/astrophysics/observational-foundations/magnitudes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/observational-foundations/magnitude-scale.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 360
X0, X1, Y0, Y1 = 70, 640, 306, 18
M_MIN, M_MAX = -30.0, 35.0          # apparent magnitude across the plot
L_MIN, L_MAX = -14.0, 12.0          # log10(F / F0) up the plot

# name, apparent visual magnitude, colour, marker, label offset (dx, dy), text anchor
OBJECTS = [
    ("Sun", -26.74, OCHRE, "circle", (10, 4), "start"),
    ("full Moon", -12.74, BLUE, "square", (10, 4), "start"),
    ("Venus at its brightest", -4.92, GREEN, "triangle", (-12, 13), "end"),
    ("Sirius", -1.46, RED, "circle", (10, 0), "start"),
    ("faintest naked-eye stars", 6.5, BLUE, "triangle", (10, 2), "start"),
    ("Sirius B", 8.44, RED, "square", (-10, 12), "end"),
    ("deepest Hubble images", 31.5, GREEN, "circle", (-12, 7), "end"),
]


def log_flux(m):
    """log10 of the flux relative to the zero point, from Pogson's definition."""
    return -0.4 * m


def px(m):
    return X0 + (m - M_MIN) / (M_MAX - M_MIN) * (X1 - X0)


def py(lf):
    return Y0 - (lf - L_MIN) / (L_MAX - L_MIN) * (Y0 - Y1)


def num(v):
    return f"{v:g}".replace("-", "−")


def marker(kind, x, y, color):
    if kind == "circle":
        return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{color}"/>'
    if kind == "square":
        return f'<rect x="{x - 4.5:.0f}" y="{y - 4.5:.0f}" width="9" height="9" fill="{color}"/>'
    pts = f"{x:.0f},{y - 6:.0f} {x - 6:.0f},{y + 4:.0f} {x + 6:.0f},{y + 4:.0f}"
    return f'<polygon points="{pts}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
m_ticks = range(-30, 36, 5)
l_ticks = range(-12, 13, 4)
ticks = "".join(f"M{px(m):.0f} {Y0}v4" for m in m_ticks)
ticks += "".join(f"M{X0} {py(l):.0f}h-4" for l in l_ticks)
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}"/>')
# Zero point: m = 0 and F = F0.
out.append(f'<path d="M{px(0):.0f} {Y0}V{py(0):.0f}H{X0}" stroke-dasharray="2 4"/>')
# The relation itself, over the whole magnitude range that fits in the plot.
m_a, m_b = max(M_MIN, -L_MAX / 0.4), min(M_MAX, -L_MIN / 0.4)
out.append(f'<path d="M{px(m_a):.0f} {py(log_flux(m_a)):.0f}L{px(m_b):.0f} '
           f'{py(log_flux(m_b)):.0f}" stroke-width="2"/>')
# Step: five magnitudes fainter is a factor 100 = 2 decades less flux.
s0, s1 = 13.0, 18.0
out.append(f'<path d="M{px(s0):.0f} {py(log_flux(s0)):.0f}H{px(s1):.0f}V{py(log_flux(s1)):.0f}" '
           f'stroke="{INK}" stroke-dasharray="5 3"/>')
out.append("</g>")
for name, m, color, kind, (dx, dy), anchor in OBJECTS:
    x, y = px(m), py(log_flux(m))
    out.append(marker(kind, x, y, color))
    out.append(f'<text x="{x + dx:.0f}" y="{y + dy:.0f}" text-anchor="{anchor}" fill="{color}">'
               f'{name}, {num(m)}</text>')

out.append('<g text-anchor="middle">')
for m in m_ticks:
    out.append(f'<text x="{px(m):.0f}" y="{Y0 + 17}">{num(m)}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 38}">apparent magnitude '
           f'(brighter to the left, fainter to the right)</text>')
out.append(f'<text transform="translate(16 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'log₁₀ of the flux relative to magnitude 0</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for l in l_ticks:
    out.append(f'<text x="{X0 - 7}" y="{py(l) + 4:.0f}">{num(l)}</text>')
out.append("</g>")
ratio = 10 ** (log_flux(s0) - log_flux(s1))
out.append(f'<text x="{px(s1) + 7:.0f}" y="{py((log_flux(s0) + log_flux(s1)) / 2) + 4:.0f}">'
           f'{s1 - s0:g} magnitudes: flux ÷ {ratio:.0f}</text>')
out.append(f'<text x="{X0 + 8}" y="{py(0) + 16:.0f}">zero point (Vega ≈ 0)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
