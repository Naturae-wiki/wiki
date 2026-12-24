"""Spin waves: picture, dispersion of a chain, and Bloch's law for europium oxide.

Top: one ferromagnetic spin wave seen along the magnetization; the transverse part of each spin is
turned by k*a = 30 degrees with respect to its neighbour.
Left: magnon energy of a nearest-neighbour chain in units of |J|S, from the formulas of the page:
2(1 - cos ka) for the ferromagnet and 2|sin ka| for the antiferromagnet.
Right: relative loss of magnetization of EuO (S = 7/2, fcc) from Bloch's T^(3/2) law and from the
mean-field equation with the same exchange constants.
Used by content/condensed-matter-physics/magnetism/spin-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/magnetism/spin-wave-dispersion-and-bloch-law.py
"""
from math import cos, pi, sin, tanh
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 380
Y0, Y1 = 330, 118                      # bottom and top pixel rows of both plots
S, A = 3.5, 0.514                      # EuO: spin, lattice constant in nm
J1, J2 = 1.212, 0.238                  # exchange constants over k_B, in K, each pair counted once
D = S * (J1 + J2) * A * A              # stiffness over k_B, K nm^2
T_MF = (12 * J1 + 6 * J2) * S * (S + 1) / 3
T_MAX, L_MAX = 20.0, 4.0               # right plot: K, per cent


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def kx(q):
    """Left plot: ka -> pixel column."""
    return 56 + (q + pi) / (2 * pi) * 250


def ey(e):
    """Left plot: energy / |J|S -> pixel row."""
    return Y0 - e / 4.4 * (Y0 - Y1)


def tx(t):
    return 398 + t / T_MAX * 240


def ly(loss):
    return Y0 - loss / L_MAX * (Y0 - Y1)


def bloch(t):
    """Per cent of the magnetization lost, from Bloch's law."""
    return 100 * 2.6124 * (t / (4 * pi * D)) ** 1.5 / (4 / A ** 3) / S


def mean_field(t):
    """Per cent lost, from m = B_S(3S/(S+1) T_MF/T m), by iteration from m = 1."""
    m = 1.0
    for _ in range(60):
        x = 3 * S / (S + 1) * T_MF / t * m
        c = (2 * S + 1) / (2 * S)
        m = c / tanh(c * x) - 1 / (2 * S) / tanh(x / (2 * S))
    return 100 * (1 - m)


def line(points, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" '
            f'stroke="{color}" stroke-width="2"{d}/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, sans-serif" font-size="12" fill="{INK}">']

# --- Top: spins seen from above ---
for j in range(13):
    x, y, phi = 42 + 48 * j, 56, pi / 6 * j
    dx, dy = cos(phi), -sin(phi)
    x2, y2 = x + 17 * dx, y + 17 * dy
    out.append(f'<circle cx="{x}" cy="{y}" r="17" fill="none" stroke="{INK}" stroke-opacity="0.35"/>')
    out.append(f'<path d="M{x} {y}L{x2:.1f} {y2:.1f}M{x2 - 6 * dx + 3.5 * dy:.1f} '
               f'{y2 - 6 * dy - 3.5 * dx:.1f}L{x2:.1f} {y2:.1f}L{x2 - 6 * dx - 3.5 * dy:.1f} '
               f'{y2 - 6 * dy + 3.5 * dx:.1f}" stroke="{RED}" stroke-width="2" fill="none"/>')
out.append(f'<text x="25" y="20">spins seen along the magnetization: the tilt turns by {it("ka")} = 30° '
           f'from site to site</text>')
out.append(f'<path d="M42 84H618M42 80v8M618 80v8" stroke="{INK}"/>')
out.append(f'<rect x="250" y="77" width="160" height="15" fill="white"/>'
           f'<text x="330" y="89" text-anchor="middle">one wavelength, 12 sites</text>')

# --- Axes ---
out.append(f'<path d="M56 {Y1}V{Y0}H306M398 {Y1}V{Y0}H638" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{kx(0):.1f} {Y0}V{Y1}" stroke="{INK}" stroke-opacity="0.3"/>')
out.append('<g text-anchor="middle">')
for q, s in ((-pi, "−π"), (-pi / 2, "−π/2"), (0, "0"), (pi / 2, "π/2"), (pi, "π")):
    out.append(f'<path d="M{kx(q):.1f} {Y0}v4" stroke="{INK}"/><text x="{kx(q):.1f}" y="{Y0 + 17}">{s}</text>')
for t in range(0, 21, 5):
    out.append(f'<path d="M{tx(t):.1f} {Y0}v4" stroke="{INK}"/><text x="{tx(t):.1f}" y="{Y0 + 17}">{t}</text>')
out.append(f'<text x="181" y="{Y0 + 38}">wave number × spacing, ka</text>')
out.append(f'<text x="518" y="{Y0 + 38}">temperature / K</text>')
out.append(f'<text transform="translate(18 224) rotate(-90)">magnon energy / |J|S</text>')
out.append('<text transform="translate(362 224) rotate(-90)">magnetization lost / %</text>')
out.append('</g><g text-anchor="end">')
for v in range(5):
    out.append(f'<path d="M56 {ey(v):.1f}h-4M398 {ly(v):.1f}h-4" stroke="{INK}"/>'
               f'<text x="48" y="{ey(v) + 4:.1f}">{v}</text><text x="390" y="{ly(v) + 4:.1f}">{v}</text>')
out.append("</g>")

# --- Curves ---
qs = [-pi + i * pi / 40 for i in range(81)]
out.append(line([(kx(q), ey(2 * (1 - cos(q)))) for q in qs], RED))
out.append(line([(kx(q), ey(2 * abs(sin(q)))) for q in qs], BLUE, "7 4"))
ts = [0.5 * i for i in range(1, 41)]
out.append(line([(tx(0), ly(0))] + [(tx(t), ly(bloch(t))) for t in ts], RED))
out.append(line([(tx(0), ly(0))] + [(tx(t), ly(mean_field(t))) for t in ts if t > 1.5], BLUE, "7 4"))
out.append(f'<text x="{kx(0):.1f}" y="{Y1 - 6}" text-anchor="middle" fill="{RED}">ferromagnet (solid)</text>')
out.append(f'<rect x="124" y="196" width="114" height="17" fill="white"/><text x="181" y="209" '
           f'text-anchor="middle" fill="{BLUE}">antiferromagnet</text>')
out.append(f'<text x="410" y="{Y1 + 8}">europium oxide</text>')
out.append(f'<text x="444" y="196" fill="{RED}">spin waves, ∝ {it("T")}'
           f'<tspan dy="-5" font-size="10">3/2</tspan></text>')
out.append(f'<text x="636" y="318" text-anchor="end" fill="{BLUE}">mean field</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
