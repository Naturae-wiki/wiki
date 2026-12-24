"""Resistivity of a metal against temperature, and resistivities of common materials.

Left: the Bloch-Grueneisen law plus a constant impurity term (Matthiessen's rule) for a model
metal with characteristic temperature 340 K, scaled to 1.68e-8 ohm m at 293 K when pure (the value
of copper), for a pure and an impure sample, with the straight line used in the linear formula.
Right: resistivities at 20 degrees Celsius on a logarithmic scale.
Used by content/electromagnetism/electric-current/resistivity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electric-current/resistivity-temperature-and-materials.py
"""
from math import exp, log10
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 330
Y0, Y1 = 270, 40
XL, XR = 50, 310            # left plot
T_MAX, R_MAX = 400.0, 3.0   # K, 1e-8 ohm m
THETA, T0, RHO0, IMPURE = 340.0, 293.15, 1.68, 0.4
XA, XB = 455, 655           # right plot, decades -8 ... 14
MATERIALS = [("silver", 1.59e-8, 0), ("copper", 1.68e-8, 0), ("iron", 9.70e-8, 0),
             ("nichrome", 1.10e-6, 0), ("sea water", 0.21, 0), ("silicon", 2.3e3, 0),
             ("glass", 1e11, 1e15)]


def bloch(t, n=400):
    """Phonon part of the resistivity, up to a constant factor (midpoint rule)."""
    top = THETA / t
    h = top / n
    xs = ((i + 0.5) * h for i in range(n))
    return (t / THETA) ** 5 * h * sum(x ** 5 / ((exp(x) - 1) * (1 - exp(-x))) for x in xs)


SCALE = RHO0 / bloch(T0)


def rho(t):
    return SCALE * bloch(t) if t > 0 else 0.0


ALPHA = (rho(T0 + 1) - rho(T0 - 1)) / (2 * RHO0)


def px(t):
    return XL + t / T_MAX * (XR - XL)


def py(r):
    return Y0 - r / R_MAX * (Y0 - Y1)


def lx(r):
    return XA + (log10(r) + 8) / 23 * (XB - XA)


def power(d):
    """10 to the power d, with Unicode superscripts."""
    return "10" + str(d).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


def poly(pts, extra):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" {extra}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{XL} {Y1}V{Y0}H{XR}M{XA} {Y0}H{XB}"/>']
ticks = "".join(f"M{px(t):.1f} {Y0}v5" for t in range(0, 401, 100))
ticks += "".join(f"M{XL} {py(r):.1f}h-5" for r in range(4))
ticks += "".join(f"M{lx(10.0 ** d):.1f} {Y0}v5" for d in range(-8, 16, 4))
out.append(f'<path d="{ticks}"/>')
temps = list(range(0, 401, 10))
out.append(poly([(px(t), py(rho(t))) for t in temps], f'stroke="{BLUE}" stroke-width="2.5"'))
out.append(poly([(px(t), py(rho(t) + IMPURE)) for t in temps],
                f'stroke="{RED}" stroke-width="2.5" stroke-dasharray="8 4"'))
t_zero = T0 - 1 / ALPHA
out.append(poly([(px(t), py(RHO0 * (1 + ALPHA * (t - T0)))) for t in (t_zero, T_MAX)],
                'stroke-dasharray="2 4" stroke-width="1.5"'))
rows = [Y1 + 14 + i * 31 for i in range(len(MATERIALS))]
for y, (_, lo, hi) in zip(rows, MATERIALS):
    out.append(f'<path d="M{XA} {y}H{XB}" stroke-opacity=".18"/>')
    if hi:
        out.append(f'<path d="M{lx(lo):.1f} {y}H{lx(hi):.1f}" stroke="{BLUE}" stroke-width="8"/>')
out.append("</g>")
out.append(f'<circle cx="{px(T0):.1f}" cy="{py(RHO0):.1f}" r="4.5"/>')
for y, (_, lo, hi) in zip(rows, MATERIALS):
    if not hi:
        out.append(f'<circle cx="{lx(lo):.1f}" cy="{y}" r="5" fill="{BLUE}"/>')

out.append('<g text-anchor="middle">')
for t in range(0, 401, 100):
    out.append(f'<text x="{px(t):.1f}" y="{Y0 + 19}">{t}</text>')
for d in range(-8, 16, 4):
    out.append(f'<text x="{lx(10.0 ** d):.1f}" y="{Y0 + 21}">{power(d)}</text>')
out.append(f'<text x="{(XL + XR) / 2}" y="{Y0 + 42}">temperature T (K)</text>')
out.append(f'<text x="{(XA + XB) / 2}" y="{Y0 + 42}">resistivity at 20 °C (Ω m)</text>')
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2}) rotate(-90)">resistivity ρ '
           f'({power(-8)} Ω m)</text>')
out.append('</g><g text-anchor="end">')
for r in range(4):
    out.append(f'<text x="{XL - 9}" y="{py(r) + 4.5:.1f}">{r}</text>')
for y, (name, *_) in zip(rows, MATERIALS):
    out.append(f'<text x="{XA - 10}" y="{y + 4.5}">{name}</text>')
out.append("</g>")
# legend of the left plot
for i, (label, style) in enumerate([
        ("impure sample", f'stroke="{RED}" stroke-width="2.5" stroke-dasharray="8 4"'),
        ("pure sample", f'stroke="{BLUE}" stroke-width="2.5"'),
        ("linear formula", f'stroke="{INK}" stroke-width="1.5" stroke-dasharray="2 4"')]):
    y = Y1 + 8 + 20 * i
    out.append(f'<path d="M{XL + 12} {y}h30" fill="none" {style}/>')
    out.append(f'<text x="{XL + 50}" y="{y + 4.5}">{label}</text>')
out.append("</svg>")

if __name__ == "__main__":
    print(f"slope coefficient at {T0} K: {ALPHA:.2e} per K")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
