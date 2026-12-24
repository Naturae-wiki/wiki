"""Gamma-ray burst: where the light comes from, and how the blast wave slows down.

Left: jet launched by a newborn black hole, with the regions of the prompt gamma rays and of the
afterglow; the distances (log scale) are those computed on the page for Gamma = 300, a variability
of 10 ms, 10^46 J (isotropic) and 10^6 atoms per cubic metre.
Right: Lorentz factor against observer time for the same numbers, coasting and then following the
t^(-3/8) law, with the jet break where it falls to 1/theta for a jet of half-angle 10 degrees.
Used by content/astrophysics/high-energy-astrophysics/gamma-ray-bursts.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/high-energy-astrophysics/gamma-ray-burst-jet-and-slowing.py
"""
from math import log10, pi, radians, tan
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"
C, M_P = 2.99792458e8, 1.67262192e-27
E_ISO, N, G0, DT, THETA = 1e46, 1e6, 300.0, 0.01, radians(10)
W, H = 680, 330

R_INT = 2 * G0**2 * C * DT
R_DEC = (3 * E_ISO / (4 * pi * N * M_P * C**2 * G0**2)) ** (1 / 3)
A = (3 * E_ISO / (4 * pi * N * M_P * C**5 * 512)) ** (1 / 8)      # Gamma = A t^(-3/8)
T_BREAK = (A * THETA) ** (8 / 3)


def gamma(t):
    return min(G0, A * t ** (-3 / 8))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: jet along x, distance from the engine on a log scale from 10^7 m to 10^16 m ---
AX, SLOPE = 150, tan(radians(13))


def jx(r):
    return 30 + (log10(r) - 7) / 9 * 300


def half(x):
    return 4 + (x - 30) * SLOPE


xe = jx(4e15)
out.append(f'<polygon points="30,{AX - 4} {xe:.1f},{AX - half(xe):.1f} {xe:.1f},{AX + half(xe):.1f} 30,{AX + 4}" '
           f'fill="{OCHRE}" fill-opacity="0.18" stroke="{OCHRE}"/>')
out.append(f'<circle cx="27" cy="{AX}" r="9" fill="{INK}"/>')
x = jx(R_INT)
for d in (-7, 0, 7):
    h = half(x + d) - 2
    out.append(f'<path d="M{x + d:.1f} {AX - h:.1f}Q{x + d + 9:.1f} {AX} {x + d:.1f} {AX + h:.1f}" '
               f'fill="none" stroke="{RED}" stroke-width="2"/>')
x2 = jx(R_DEC)
h = half(x2)
out.append(f'<path d="M{x2:.1f} {AX - h:.1f}Q{x2 + 14:.1f} {AX} {x2:.1f} {AX + h:.1f}" '
           f'fill="none" stroke="{BLUE}" stroke-width="5"/>')
out.append(f'<text x="16" y="{AX + 32}">black</text><text x="16" y="{AX + 48}">hole</text>')
out.append(f'<text x="{x:.0f}" y="58" text-anchor="middle" fill="{RED}">shells collide:</text>'
           f'<text x="{x:.0f}" y="75" text-anchor="middle" fill="{RED}">gamma rays</text>')
out.append(f'<path d="M{x:.1f} 80V{AX - half(x) - 3:.1f}" stroke="{RED}"/>')
out.append(f'<text x="{x2:.0f}" y="36" text-anchor="middle" fill="{BLUE}">gas swept up:</text>'
           f'<text x="{x2:.0f}" y="53" text-anchor="middle" fill="{BLUE}">afterglow</text>')
out.append(f'<path d="M{x2:.1f} 58V{AX - h - 4:.1f}" stroke="{BLUE}"/>')
out.append(f'<path d="M30 272H330' + "".join(f"M{jx(10.0**k):.1f} 272v5" for k in range(7, 17))
           + f'" fill="none" stroke="{INK}"/>')
sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
out.append('<g text-anchor="middle">')
out += [f'<text x="{jx(10.0**k):.1f}" y="293">10{str(k).translate(sup)}</text>' for k in range(7, 17, 3)]
out.append('<text x="180" y="317">distance from the centre (m)</text></g>')
out.append('<text x="12" y="16">the jet (not to scale sideways)</text>')

# --- Right: Gamma(t) ---
X0, X1, Y0, Y1 = 408, 663, 272, 34


def px(t):
    return X0 + log10(t) / 7 * (X1 - X0)


def py(g):
    return Y0 - log10(g) / 3 * (Y0 - Y1)


out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}' + "".join(f"M{px(10.0**k):.1f} {Y0}v5" for k in range(8))
           + "".join(f"M{X0} {py(10.0**k):.1f}h-5" for k in range(4)) + f'" fill="none" stroke="{INK}"/>')
t_on = (A / G0) ** (8 / 3)
pts = [(t, gamma(t)) for t in (1, t_on, 3e6)]
out.append('<polyline points="' + " ".join(f"{px(t):.1f},{py(g):.1f}" for t, g in pts)
           + f'" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
gb = 1 / THETA
out.append(f'<path d="M{X0} {py(gb):.1f}H{px(T_BREAK):.1f}V{Y0}" fill="none" stroke="{RED}" stroke-dasharray="6 4"/>')
out.append(f'<circle cx="{px(T_BREAK):.1f}" cy="{py(gb):.1f}" r="5" fill="{RED}"/>')
out.append(f'<text x="{X0 + 8}" y="{py(gb) - 8:.1f}" fill="{RED}">1/θ = {gb:.1f}</text>')
out.append(f'<text x="{px(T_BREAK) + 4:.1f}" y="{py(gb) - 12:.1f}" fill="{RED}">jet break</text>')
out.append(f'<text x="{px(700):.0f}" y="{py(75):.0f}" fill="{BLUE}">slope −3/8</text>')
out.append('<g text-anchor="middle">')
out += [f'<text x="{px(10.0**k):.1f}" y="{Y0 + 21}">{s}</text>'
        for k, s in ((0, "1"), (2, "100"), (4, "10⁴"), (6, "10⁶"))]
out.append(f'<text x="{(X0 + X1) / 2:.0f}" y="{Y0 + 45}">time since the burst (s)</text>')
out.append(f'<text transform="translate(364 {(Y0 + Y1) / 2:.0f}) rotate(-90)">Lorentz factor</text></g>')
out.append('<g text-anchor="end">')
out += [f'<text x="{X0 - 8}" y="{py(10.0**k) + 5:.1f}">{10**k}</text>' for k in range(4)]
out.append(f'</g><text x="{X0}" y="16">the blast wave slows down</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
