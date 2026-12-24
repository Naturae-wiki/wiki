"""Quantities of BCS theory, computed from the gap equation.

Left: pair occupation v^2 = (1 - x/E)/2 and excitation energy E = sqrt(x^2 + D^2) against the
electron energy x measured from the Fermi level, all in units of the gap D at zero temperature.
Right: the gap against temperature, from the weak-coupling gap equation written without cut-off,
ln(D0/D) = 2 * integral of f(E)/E dx (x from 0 to infinity), and the electronic specific heat
divided by its normal value at the critical temperature.
Used by content/condensed-matter-physics/superconductivity/bcs-theory.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/superconductivity/bcs-gap-and-spectrum.py
"""
from math import exp, log, pi, sinh, sqrt, cosh
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 300
Y0, Y1 = 248, 40
TC = exp(0.5772156649) / pi            # critical temperature in units of D0/k_B


def integral(func, top, n=1500):
    """Integral from 0 to infinity of an even, decaying function; x = sinh(s), Simpson's rule."""
    h = top / n
    total = func(0.0) * 1.0
    for i in range(1, n + 1):
        x = sinh(i * h)
        total += func(x) * cosh(i * h) * (4 if i % 2 else 2)
    return total * h / 3


def fermi(e, t):
    return 1 / (exp(e / t) + 1) if e / t < 600 else 0.0


def gap(t):
    """Gap / D0 at temperature t (units D0/k_B) by bisection."""
    lo, hi = 1e-6, 1.0
    for _ in range(40):
        d = (lo + hi) / 2
        g = -log(d) - 2 * integral(lambda x: fermi(sqrt(x * x + d * d), t) / sqrt(x * x + d * d), 4.5)
        lo, hi = (d, hi) if g > 0 else (lo, d)
    return (lo + hi) / 2


def specific_heat(t, d, slope):
    """c_s / c_n(Tc); slope = d(D^2)/dt."""
    def f(x):
        e = sqrt(x * x + d * d)
        w = fermi(e, t) * (1 - fermi(e, t))
        return w * (e * e / t - slope / 2)
    return 2 * integral(f, 4.5) / t / (pi * pi / 3 * TC)


def line(points, color, dash="", width=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" '
            f'stroke="{color}" stroke-width="{width}"{d}/>')


def lx(x):
    return 48 + (x + 4) / 8 * 256


def ly(e):
    return Y0 - e / 4.2 * (Y0 - Y1)


def rx(t):
    return 390 + t / 1.4 * 250


def ry(v):
    return Y0 - v / 2.6 * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<path d="M48 {Y1}V{Y0}H304M390 {Y1}V{Y0}H640" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{lx(0):.1f} {Y0}V{Y1}" stroke="{INK}" stroke-opacity="0.3"/>')

# --- Left ---
xs = [-4 + 0.1 * i for i in range(81)]
out.append(line([(lx(-4), ly(4)), (lx(0), ly(0)), (lx(4), ly(4))], INK, "2 4", 1.4))
out.append(line([(lx(x), ly(sqrt(x * x + 1))) for x in xs if x * x < 16.5], RED))
out.append(line([(lx(x), ly((1 - x / sqrt(x * x + 1)) / 2)) for x in xs], BLUE, "7 4"))
out.append(f'<rect x="126" y="112" width="100" height="32" fill="white"/>'
           f'<text x="176" y="125" text-anchor="middle" fill="{RED}">excitation</text>'
           f'<text x="176" y="140" text-anchor="middle" fill="{RED}">energy</text>')
out.append(f'<path d="M{lx(0):.1f} {ly(0) - 1:.1f}V{ly(1) + 2:.1f}" stroke="{RED}" stroke-width="3"/>'
           f'<rect x="{lx(0) + 7:.1f}" y="{ly(0.8):.1f}" width="25" height="14" fill="white"/>'
           f'<text x="{lx(0) + 8:.1f}" y="{ly(0.58):.1f}" fill="{RED}">gap</text>')
out.append(f'<text x="54" y="{ly(1) - 6:.1f}" fill="{BLUE}">pair filled</text>'
           f'<text x="300" y="{ly(0.2):.1f}" text-anchor="end" fill="{BLUE}">pair empty</text>')

# --- Right ---
ts = [0.12 + 0.04 * i for i in range(20)] + [0.92, 0.94, 0.96, 0.975, 0.99, 0.998]
ds = [gap(t * TC) for t in ts]
out.append(line([(rx(0), ry(1))] + [(rx(t), ry(d)) for t, d in zip(ts, ds)] + [(rx(1), ry(0))], RED))
cs = [(0.0, 0.0)]
for t, d in zip(ts, ds):
    if t > 0.985:
        continue
    e = 0.004
    slope = (gap((t + e) * TC) ** 2 - gap((t - e) * TC) ** 2) / (2 * e * TC)
    cs.append((t, specific_heat(t * TC, d, slope)))
cs.append((1.0, 1 + 1.426))
out.append(line([(rx(t), ry(c)) for t, c in cs] + [(rx(1), ry(1)), (rx(1.4), ry(1.4))], BLUE, "7 4"))
out.append(line([(rx(0), ry(0)), (rx(1), ry(1))], INK, "2 4", 1.4))
out.append(f'<text x="{rx(0.05):.1f}" y="{ry(1.08):.1f}" fill="{RED}">gap</text>'
           f'<text x="{rx(0.86):.1f}" y="{ry(1.95):.1f}" text-anchor="end" fill="{BLUE}">specific heat</text>'
           f'<text x="{rx(1.06):.1f}" y="{ry(0.86):.1f}">normal</text>')

# --- Axis labels ---
out.append('<g text-anchor="middle">')
for x in (-4, -2, 0, 2, 4):
    out.append(f'<text x="{lx(x):.1f}" y="{Y0 + 17}">{str(x).replace("-", "−")}</text>')
for t in (0, 0.5, 1):
    out.append(f'<text x="{rx(t):.1f}" y="{Y0 + 17}">{t:g}</text>')
out.append(f'<text x="176" y="{Y0 + 38}">electron energy from Fermi level, ξ / Δ₀</text>'
           f'<text x="515" y="{Y0 + 38}">temperature, T / Tc</text>')
out.append('<text transform="translate(16 144) rotate(-90)">energy / Δ₀; occupation</text>'
           '<text transform="translate(354 144) rotate(-90)">Δ / Δ₀;  c / c normal at Tc</text>')
out.append('</g><g text-anchor="end">')
for v in range(5):
    out.append(f'<text x="42" y="{ly(v) + 4:.1f}">{v}</text>')
for v in range(3):
    out.append(f'<text x="384" y="{ry(v) + 4:.1f}">{v}</text>')
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
for t, d in zip(ts, ds):
    print(f"{t:.3f} {d:.4f}", end="; ")
print([(round(t, 3), round(c, 3)) for t, c in cs])
