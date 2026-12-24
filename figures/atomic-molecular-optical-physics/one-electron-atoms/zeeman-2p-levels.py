"""Zeeman effect of the hydrogen 2p levels, from 0 to 1 tesla.

Solid curves: the exact energies of the six 2p states (spin-orbit coupling plus the Zeeman term,
diagonalised within each value of m_j; nuclear spin ignored), relative to 2p_1/2 at zero field.
The zero-field splitting is the 10.95 GHz fine-structure interval of the fine-structure page.
Dashed lines: the weak-field prediction g_J m_j mu_B B, with g_J = 4/3 for 2p_3/2 and 2/3 for
2p_1/2. The two agree while mu_B B is small compared with the fine-structure interval, and part
ways as the field grows toward the Paschen-Back regime.
Used by content/atomic-molecular-optical-physics/one-electron-atoms/zeeman-effect.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/one-electron-atoms/zeeman-2p-levels.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MU_B = 13.996245          # Bohr magneton over Planck's constant, GHz per tesla (CODATA)
FS = 10.95                # 2p_3/2 - 2p_1/2 interval, GHz
A = 2 * FS / 3            # spin-orbit constant: H_SO = A (L.S)/hbar^2, so E(3/2) - E(1/2) = 3A/2
B_MAX, E_MIN, E_MAX = 1.0, -20.0, 40.0
W, H = 620, 330
X0, X1, Y0, Y1 = 70, 500, 290, 20


def lande(j, l, s=0.5):
    return 1 + (j * (j + 1) - l * (l + 1) + s * (s + 1)) / (2 * j * (j + 1))


def exact(mj, b):
    """Exact 2p energies with given m_j at field b (tesla), relative to 2p_1/2 at b = 0.
    Returns (upper, lower) for |m_j| = 1/2, or (single,) for |m_j| = 3/2."""
    shift = A  # E(2p_1/2, B = 0) = -A for H = A L.S; add A so that it sits at zero
    if abs(mj) == 1.5:
        ml, ms = (1, 0.5) if mj > 0 else (-1, -0.5)
        return (A * ml * ms + MU_B * b * (ml + 2 * ms) + shift,)
    ml1, ml2 = mj - 0.5, mj + 0.5          # states (ml1, +1/2) and (ml2, -1/2)
    d1 = A * ml1 * 0.5 + MU_B * b * (ml1 + 1)
    d2 = -A * ml2 * 0.5 + MU_B * b * (ml2 - 1)
    off = A / 2 * sqrt(2 - ml1 * (ml1 + 1))
    mean, half = (d1 + d2) / 2, sqrt(((d1 - d2) / 2) ** 2 + off * off)
    return (mean + half + shift, mean - half + shift)


def weak(mj, j, b):
    return (FS if j == 1.5 else 0.0) + lande(j, 1) * mj * MU_B * b


def px(b):
    return round(X0 + b / B_MAX * (X1 - X0))


def py(e):
    return round(Y0 - (e - E_MIN) / (E_MAX - E_MIN) * (Y0 - Y1))


BS = [k / 50 for k in range(51)]
# Each curve: (m_j, j at zero field, index in exact(), label)
CURVES = [(1.5, 1.5, 0), (0.5, 1.5, 0), (-0.5, 1.5, 0), (-1.5, 1.5, 0),
          (0.5, 0.5, 1), (-0.5, 0.5, 1)]
FRAC = {1.5: "+3/2", 0.5: "+1/2", -0.5: "−1/2", -1.5: "−3/2"}

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# weak-field example field
out.append(f'<rect x="{px(0)}" y="{Y1}" width="{px(0.1) - px(0)}" height="{Y0 - Y1}" '
           f'fill="{OCHRE}" fill-opacity="0.15"/>')
ticks = "".join(f"M{px(b / 5)} {Y0}v4" for b in range(6))
ticks += "".join(f"M{X0} {py(e)}h-4" for e in range(-20, 41, 10))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {py(0)}H{X1}" stroke="{INK}" stroke-opacity="0.3"/>')
for mj, j, k in CURVES:
    color = BLUE if j == 1.5 else RED
    pts = " ".join(f"{px(b)},{py(exact(mj, b)[k])}" for b in BS)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"/>')
    lin = f"M{px(0)} {py(weak(mj, j, 0))}L{px(B_MAX)} {py(weak(mj, j, B_MAX))}"
    out.append(f'<path d="{lin}" stroke="{color}" stroke-dasharray="5 4"/>')
    # marker at the right end of each exact curve: circle for 2p_3/2, square for 2p_1/2
    xe, ye = px(B_MAX), py(exact(mj, B_MAX)[k])
    if j == 1.5:
        out.append(f'<circle cx="{xe}" cy="{ye}" r="4" fill="{color}"/>')
    else:
        out.append(f'<rect x="{xe - 4}" y="{ye - 4}" width="8" height="8" fill="{color}"/>')
    out.append(f'<text x="{xe + 9}" y="{ye + 4}" fill="{color}">m = {FRAC[mj]}</text>')
out.append('<g text-anchor="middle">')
for b in range(6):
    out.append(f'<text x="{px(b / 5)}" y="{Y0 + 17}">{b / 5:.1f}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 36}">magnetic field B (tesla)</text>')
out.append(f'<text transform="translate(18 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'energy / h (GHz), from 2p₁/₂ at B = 0</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for e in range(-20, 41, 10):
    out.append(f'<text x="{X0 - 7}" y="{py(e) + 4}">{str(e).replace("-", "−")}</text>')
out.append("</g>")
out.append(f'<text x="{X0 + 4}" y="{py(FS + 6)}" fill="{BLUE}">2p₃/₂</text>')
out.append(f'<text x="{X0 + 6}" y="{py(0) + 16}" fill="{RED}">2p₁/₂</text>')
out.append(f'<text x="{px(0.1) + 4}" y="{Y1 + 14}" font-size="11">weak field</text>')
out.append(f'<text x="{px(0.1) + 4}" y="{Y1 + 28}" font-size="11">(B ≤ 0.1 T)</text>')
out.append(f'<text x="{px(0.36)}" y="{Y1 + 14}" font-size="11">solid: exact</text>')
out.append(f'<text x="{px(0.36)}" y="{Y1 + 28}" font-size="11">dashed: g m μB B</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
