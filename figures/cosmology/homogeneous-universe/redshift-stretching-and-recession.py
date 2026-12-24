"""Cosmological redshift: a stretched wave, and what a redshift says about recession speed.

(a) The same wave train and the same comoving galaxies at scale factors 0.5, 0.75 and 1: the
wavelength grows in proportion to the distances. (b) Recession speed today, in units of c, of a
galaxy seen at redshift z: matter-only expanding universe, 2(1 - 1/sqrt(1+z)), against the linear
law v = cz and the special-relativistic Doppler formula.
Used by content/cosmology/homogeneous-universe/cosmological-redshift.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/homogeneous-universe/redshift-stretching-and-recession.py
"""
from math import pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 330
Y0, Y1 = 272, 44


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       text(8, 20, "(a) Light and galaxies stretched together", "start")]

# --- (a) three moments; galaxies on a comoving grid of 88 px at a = 1, two waves per cell ---
X, CELL, WAVE = 26, 88, 44
for a, y in ((0.5, 74), (0.75, 156), (1.0, 238)):
    n = 3
    out.append(f'<path d="M{X} {y + 26}h{n * CELL * a:.0f}" stroke="{INK}"/>')
    for i in range(n + 1):
        out.append(f'<circle cx="{X + i * CELL * a:.0f}" cy="{y + 26}" r="4.5"/>')
    pts = " ".join(f"{X + i * WAVE * a / 12:.1f},{y - 13 * sin(2 * pi * i / 12):.1f}"
                   for i in range(12 * 6 + 1))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2"/>')
    out.append(text(X - 8, y - 20, f'<tspan font-style="italic">a</tspan> = {a:g}', "start"))
out.append(text(X + 1.5 * CELL, 290, "galaxies keep their grid places"))

# --- (b) recession speed against redshift ---
L, R, ZM, VM = 372, 660, 4.0, 1.6
def px(z): return L + z / ZM * (R - L)
def py(v): return Y0 - v / VM * (Y0 - Y1)


out.append(text(L - 40, 20, "(b) Recession speed today at redshift z", "start"))
out.append(f'<path d="M{L} {Y1}V{Y0}H{R}" fill="none" stroke="{INK}"/>')
for z in range(5):
    out.append(f'<path d="M{px(z):.0f} {Y0}v4" stroke="{INK}"/>' + text(px(z), Y0 + 20, z))
for v in (0, 0.5, 1, 1.5):
    out.append(f'<path d="M{L} {py(v):.1f}h-4" stroke="{INK}"/>' + text(L - 7, py(v) + 4, f"{v:g}", "end"))
out.append(f'<path d="M{L} {py(1):.1f}H{R}" stroke="{INK}" stroke-width="0.8" stroke-dasharray="1 4"/>')
CURVES = ((lambda z: z, 1.55, INK, "7 4"),
          (lambda z: 2 * (1 - 1 / sqrt(1 + z)), ZM, BLUE, ""),
          (lambda z: ((1 + z) ** 2 - 1) / ((1 + z) ** 2 + 1), ZM, RED, "2 4"))
for f, zmax, color, dash in CURVES:
    pts = " ".join(f"{px(i * zmax / 40):.1f},{py(f(i * zmax / 40)):.1f}" for i in range(41))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.4"'
               + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
out.append(text(px(1.65), py(1.5), "v = cz", "start"))
out.append(text(px(1.55), py(1.27), "expanding universe,", "start", BLUE))
out.append(text(px(1.55), py(1.27) + 16, "matter only", "start", BLUE))
out.append(text(px(1.75), py(0.62), "special-relativistic", "start", RED))
out.append(text(px(1.75), py(0.62) + 16, "Doppler formula", "start", RED))
out.append(text((L + R) / 2, Y0 + 42, "redshift z"))
out.append(text(0, 0, "speed / c", extra=f' transform="translate({L - 40} {(Y0 + Y1) // 2}) rotate(-90)"'))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
