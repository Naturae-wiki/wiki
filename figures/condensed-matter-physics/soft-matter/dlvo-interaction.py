"""DLVO interaction energy between two equal charged spheres in salt water.

V(h) = -A a / (12 h) + 2 pi eps0 eps_r a psi0^2 exp(-h / lambda_D), in units of k_B T, against the
surface-to-surface gap h, for spheres of radius a = 100 nm, an assumed Hamaker constant
A = 1.0e-20 J, surface potential psi0 = 25 mV, water (eps_r = 78.5) at 298 K, and a 1:1 salt at
1, 10 and 100 mM. Both terms use the Derjaguin approximation (h much smaller than a); the
repulsion is the weak-overlap, low-potential form. The barrier falls from about 44 k_B T to about
4 k_B T as the salt screens the repulsion.
Used by content/condensed-matter-physics/soft-matter/colloids.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/soft-matter/dlvo-interaction.py
"""
from math import exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
E0, KB, E, NA = 8.8541878128e-12, 1.380649e-23, 1.602176634e-19, 6.02214076e23
ER, T, A, RAD, PSI = 78.5, 298.0, 1.0e-20, 100e-9, 0.025
KT = KB * T
SALTS = [(1, BLUE, "7 4", "circle"), (10, GREEN, "2 4", "square"), (100, RED, "", "triangle")]


def debye(c_mM):
    """Debye length in m for a 1:1 salt of concentration c (mM = mol/m^3)."""
    return sqrt(E0 * ER * KT / (2 * c_mM * NA * E * E))


def V(h, lam):
    """Interaction energy in units of k_B T at gap h (m)."""
    return (-A * RAD / (12 * h) + 2 * pi * E0 * ER * RAD * PSI ** 2 * exp(-h / lam)) / KT


W, H = 620, 330
X0, X1, Y0, Y1 = 70, 590, 280, 20
H_MIN, H_MAX, V_MIN, V_MAX = 0.0, 20.0, -20.0, 50.0  # nm, k_B T


def px(h_nm):
    return round(X0 + (h_nm - H_MIN) / (H_MAX - H_MIN) * (X1 - X0))


def py(v):
    v = max(V_MIN, min(V_MAX, v))
    return round(Y0 - (v - V_MIN) / (V_MAX - V_MIN) * (Y0 - Y1))


def marker(kind, x, y, col):
    if kind == "circle":
        return f'<circle cx="{x}" cy="{y}" r="4.5" fill="{col}"/>'
    if kind == "square":
        return f'<rect x="{x - 4}" y="{y - 4}" width="8" height="8" fill="{col}"/>'
    return f'<polygon points="{x},{y - 5} {x - 5},{y + 4} {x + 5},{y + 4}" fill="{col}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">',
       f'<path d="M{X0} {Y1}V{Y0}H{X1}"/>',
       f'<path d="M{X0} {py(0)}H{X1}" stroke-width="0.6" stroke-dasharray="1 3"/>',
       '<path d="' + "".join(f"M{px(h)} {Y0}v4" for h in range(0, 21, 5))
       + "".join(f"M{X0} {py(v)}h-4" for v in range(-20, 51, 10)) + '"/>']
peaks = []
for c, col, dash, kind in SALTS:
    lam = debye(c)
    hs = [0.25 + i * 0.05 for i in range(35)] + [2.0 + i * 0.2 for i in range(91)]
    pts = " ".join(f"{px(h)},{py(V(h * 1e-9, lam))}" for h in hs)
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{col}" stroke-width="2"{st}/>')
    vs = [V(h * 1e-9, lam) for h in hs]
    k = vs.index(max(vs))
    peaks.append((c, col, kind, hs[k], vs[k], lam))
out.append("</g>")
for c, col, kind, hm, vm, lam in peaks:
    out.append(marker(kind, px(hm), py(vm), col))
out.append('<g text-anchor="middle">')
for h in range(0, 21, 5):
    out.append(f'<text x="{px(h)}" y="{Y0 + 17}">{h}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 40}">gap between the surfaces, h (nm)</text>')
out.append(f'<text transform="translate(20 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'interaction energy V / kBT</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for v in range(-20, 51, 10):
    out.append(f'<text x="{X0 - 7}" y="{py(v) + 4}">{str(v).replace("-", "−")}</text>')
out.append("</g>")
ly = 40
for c, col, kind, hm, vm, lam in peaks:
    out.append(marker(kind, 352, ly - 4, col))
    out.append(f'<text x="364" y="{ly}" fill="{col}">{c} mM salt: λD = {lam * 1e9:.1f} nm, '
               f'barrier {vm:.0f} kBT</text>')
    ly += 20
out.append(f'<text x="{px(0.6)}" y="{Y0 - 8}" font-size="11">primary minimum (contact)</text>')
out.append(f'<text x="{px(5.5)}" y="{py(-7)}" font-size="11" fill="{RED}">secondary minimum</text>')
out.append(f'<text x="352" y="{ly + 4}" font-size="11">markers: top of the barrier</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
