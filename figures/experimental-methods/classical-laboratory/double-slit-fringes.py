"""Young's double-slit fringes as seen on a screen in the laboratory.

He-Ne laser light (632.8 nm) through two slits 0.25 mm apart, each 0.05 mm wide, on a screen 1.50 m
away. In the far-field, small-angle approximation the intensity is
I(y) = cos^2(pi d y / (lambda L)) * sinc^2(pi a y / (lambda L)):
bright fringes every lambda L / d = 3.80 mm under a single-slit envelope whose first zeros are at
lambda L / a = 18.98 mm, where the fifth-order fringes are missing.
Used by content/experimental-methods/classical-laboratory/optics-experiments.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/classical-laboratory/double-slit-fringes.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
LAM, D, A, L = 632.8e-9, 0.25e-3, 0.05e-3, 1.50
SPACING = LAM * L / D * 1e3      # mm
ENV_ZERO = LAM * L / A * 1e3     # mm
Y_MAX = 25.0                     # mm, half-width of the plot


def envelope(y):
    """Single-slit factor sinc^2 at screen position y (mm)."""
    b = pi * A * y * 1e-3 / (LAM * L)
    return 1.0 if b == 0 else (sin(b) / b) ** 2


def intensity(y):
    return cos(pi * D * y * 1e-3 / (LAM * L)) ** 2 * envelope(y)


def px(y):
    return round(330 + y / Y_MAX * 280)


def py(i):
    return round(240 - i * 190)


def text(x, y, s, anchor="middle", size=12, color=INK):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="Helvetica, Arial, sans-serif">']
out.append(f'<path d="M50 40 V240 H610" fill="none" stroke="{INK}" stroke-width="1.2"/>')
for y in range(-25, 26, 5):
    out.append(f'<line x1="{px(y)}" y1="240" x2="{px(y)}" y2="245" stroke="{INK}"/>')
    out.append(text(px(y), 258, str(y).replace("-", "−"), size=11))
for i in (0, 0.5, 1):
    out.append(f'<line x1="45" y1="{py(i)}" x2="50" y2="{py(i)}" stroke="{INK}"/>')
    out.append(text(41, py(i) + 4, i, "end", 11))
out.append(text(330, 282, "position on the screen y (mm)"))
out.append(f'<text x="18" y="140" font-size="12" text-anchor="middle" fill="{INK}" '
           f'transform="rotate(-90 18 140)">relative intensity</text>')
# envelope
pts = " ".join(f"{px(y / 10)},{py(envelope(y / 10))}" for y in range(-250, 251, 5))
out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="7 4"/>')
# fringes
pts = " ".join(f"{px(y / 16)},{py(intensity(y / 16))}" for y in range(-400, 401))
out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="1.6"/>')
# spacing bracket between the 0th and 1st bright fringes
x0, x1, yb = px(0), px(SPACING), 30
out.append(f'<path d="M{x0} {yb + 6} V{yb} H{x1} V{yb + 6}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
out.append(text((x0 + x1) // 2 + 34, yb - 6, f"λL/d = {SPACING:.2f} mm", "start", 11))
# envelope zeros
for s in (-1, 1):
    x = px(s * ENV_ZERO)
    out.append(f'<circle cx="{x}" cy="{py(0)}" r="4" fill="none" stroke="{GREEN}" stroke-width="1.8"/>')
out.append(text(px(ENV_ZERO) + 6, py(0) - 30, f"λL/a = {ENV_ZERO:.1f} mm:", "start", 11, GREEN))
out.append(text(px(ENV_ZERO) + 6, py(0) - 16, "5th order missing", "start", 11, GREEN))
out.append(text(600, 70, "fringes", "end", 11, RED))
out.append(text(600, 86, "single-slit envelope", "end", 11, BLUE))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
