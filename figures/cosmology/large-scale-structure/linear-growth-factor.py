"""Linear growth factor D(a) of matter density perturbations in three model universes.

D(a) is the growing solution of  delta'' + 2 H delta' = 4 pi G rho_m delta  (primes: d/dt),
normalised so that D = a at early times, when every model is matter dominated. For matter plus
a cosmological constant and/or curvature the growing solution is

    D(a) = (5/2) Omega_m E(a) * integral_0^a da' / (a' E(a'))^3,   E = H / H0,

evaluated here by Simpson's rule. Curves: Einstein-de Sitter (Omega_m = 1, D = a exactly), flat
with a cosmological constant (Omega_m = 0.315), and open without one (Omega_m = 0.315).
Used by content/cosmology/large-scale-structure/cosmological-perturbations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/large-scale-structure/linear-growth-factor.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 560, 380
X0, X1, Y0, Y1 = 70, 440, 330, 20
OMEGA_M = 0.315


def hubble(a, om, ol):
    """E(a) = H / H0 for matter, a cosmological constant and curvature."""
    return sqrt(om / a ** 3 + (1 - om - ol) / a ** 2 + ol)


def growth(a, om, ol, steps=2000):
    """Growing mode D(a), normalised to D = a for a -> 0."""
    def f(x):
        return 0.0 if x == 0 else 1 / (x * hubble(x, om, ol)) ** 3
    h = a / steps
    s = f(0) + f(a) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, steps))
    return 2.5 * om * hubble(a, om, ol) * s * h / 3


# label, Omega_m, Omega_Lambda, colour, dash pattern, marker
MODELS = [
    ("Einstein–de Sitter: D = a", 1.0, 0.0, INK, "", "circle"),
    (f"flat, Ωₘ = {OMEGA_M}, with Λ", OMEGA_M, 1 - OMEGA_M, RED, "8 4", "square"),
    (f"open, Ωₘ = {OMEGA_M}, no Λ", OMEGA_M, 0.0, BLUE, "2 4", "triangle"),
]


def px(a):
    return round(X0 + a * (X1 - X0))


def py(d):
    return round(Y0 - d * (Y0 - Y1))


def marker(kind, x, y, color):
    if kind == "circle":
        return f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>'
    if kind == "square":
        return f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" fill="{color}"/>'
    return f'<polygon points="{x},{y - 6} {x - 6},{y + 5} {x + 6},{y + 5}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{X0} {Y1}V{Y0}H{X1}"/>']
ticks = "".join(f"M{px(i / 5)} {Y0}v5M{X0} {py(i / 5)}h-5" for i in range(6))
out.append(f'<path d="{ticks}"/>')
ends = []
for label, om, ol, color, dash, kind in MODELS:
    pts = " ".join(f"{px(i / 50)},{py(growth(i / 50, om, ol) if i else 0)}" for i in range(0, 51, 5))
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2"{style}/>')
    ends.append(growth(1.0, om, ol))
out.append("</g>")
for (label, om, ol, color, dash, kind), d1 in zip(MODELS, ends):
    out.append(marker(kind, px(1), py(d1), color))
    out.append(f'<text x="{px(1) + 12}" y="{py(d1) + 4}" fill="{color}">D(1) = {d1:.2f}</text>')
# Legend
for i, (label, om, ol, color, dash, kind) in enumerate(MODELS):
    y = 38 + 22 * i
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{X0 + 16} {y}h34" stroke="{color}" stroke-width="2"{style}/>')
    out.append(marker(kind, X0 + 33, y, color))
    out.append(f'<text x="{X0 + 58}" y="{y + 4}">{label}</text>')
out.append('<g text-anchor="middle">')
for i in range(6):
    out.append(f'<text x="{px(i / 5)}" y="{Y0 + 20}">{i / 5:g}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 42}">scale factor a (today a = 1)</text>')
out.append(f'<text transform="translate(18 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'linear growth factor D(a)</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for i in range(6):
    out.append(f'<text x="{X0 - 9}" y="{py(i / 5) + 4}">{i / 5:g}</text>')
out.append("</g>")
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
