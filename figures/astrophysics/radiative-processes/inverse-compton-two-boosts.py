"""Inverse Compton scattering: two frame changes, and the spectrum they produce.

Left: a photon of energy eps meets an electron of Lorentz factor gamma head-on, in the laboratory,
in the electron's rest frame, and in the laboratory again. Right: computed distribution of the
scattered energy eps1 for isotropic photons of one energy (Thomson regime, gamma >> 1), as a
function of x = eps1/(4 gamma^2 eps): number of photons, 3 (2x ln x + x + 1 - 2x^2), and the energy
they carry, 9x (2x ln x + x + 1 - 2x^2), both with unit area.
Used by content/astrophysics/radiative-processes/inverse-compton-scattering.md.
Run: python figures/astrophysics/radiative-processes/inverse-compton-two-boosts.py
"""
from math import log
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
X0, X1, Y0, Y1 = 390, 640, 272, 40
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="start", color=INK):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def arrow(x1, x2, y, color, wave=0):
    """Horizontal arrow from x1 to x2; with wave > 0 a wiggly photon of that wavelength."""
    d = 1 if x2 > x1 else -1
    path = f"M{x1} {y}"
    if wave:
        n = int(abs(x2 - x1) - 10) // wave
        path += "".join(f"q{d * wave / 4:g} -7 {d * wave / 2:g} 0t{d * wave / 2:g} 0" for _ in range(n))
    path += f"L{x2 - 8 * d} {y}"
    out.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="2"/>'
               f'<path d="M{x2} {y}l{-10 * d} -5v10z" fill="{color}"/>')


def electron(x, y):
    out.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{INK}"/>'
               f'<path d="M{x - 4} {y}h8" stroke="#fff" stroke-width="2"/>')


# --- Left: the three steps ---
text(10, 20, "1. laboratory, before")
electron(40, 55)
arrow(52, 130, 55, INK)
text(90, 78, f"Lorentz factor γ", "middle")
arrow(310, 190, 55, RED, 24)
text(250, 78, f"energy ε", "middle", RED)

text(10, 122, "2. electron at rest")
electron(160, 165)
arrow(310, 180, 153, RED, 12)
text(250, 140, f"arrives with ≈ 2γε", "middle", RED)
arrow(180, 310, 177, BLUE, 12)
text(250, 200, f"leaves with ≈ 2γε", "middle", BLUE)

text(10, 242, "3. laboratory, after")
electron(40, 280)
arrow(52, 130, 280, INK)
arrow(180, 310, 280, BLUE, 6)
text(250, 304, f"energy ≈ 4γ²ε", "middle", BLUE)


# --- Right: spectrum ---
def number(x):
    return 3 * (2 * x * log(x) + x + 1 - 2 * x * x) if x > 0 else 3.0


def px(x):
    return X0 + x * (X1 - X0)


def py(y):
    return Y0 - y / 3.2 * (Y0 - Y1)


ticks = "".join(f"M{px(i / 4):.1f} {Y0}v5" for i in range(5))
ticks += "".join(f"M{X0} {py(i):.1f}h-5" for i in range(4))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
xs = [i / 50 for i in range(51)]
for f, color, dash in ((number, RED, ""), (lambda x: 3 * x * number(x), BLUE, ' stroke-dasharray="7 4"')):
    pts = " ".join(f"{px(x):.1f},{py(f(x)):.1f}" for x in xs)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.2"{dash}/>')
out.append(f'<path d="M{px(1 / 3):.1f} {Y0}V{py(2.3):.1f}" stroke="{INK}" stroke-dasharray="2 3"/>')
text(px(1 / 3) + 4, py(2.3) + 2, f"mean: ⅓, i.e. 4⁄3 γ²ε")
text(px(0.09), py(2.75), "number of photons", color=RED)
text(px(0.62), py(1.62), "energy carried", color=BLUE)
for i in range(5):
    text(px(i / 4), Y0 + 20, f"{i / 4:g}", "middle")
for i in range(4):
    text(X0 - 9, py(i) + 5, str(i), "end")
text((X0 + X1) / 2, Y0 + 44, f"scattered energy / 4γ²ε", "middle")
text(X0 - 10, 24, "distribution (unit area)")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
