"""Two identical particles on two sites, in occupation-number language.

Left: the three two-boson states |2,0>, |1,1>, |0,2> joined by the hopping term, with matrix element
-sqrt(2) J, and the single two-fermion state. Right: energies of the Hamiltonian
-J (a1+ a2 + a2+ a1) + (U/2) sum n(n-1) as functions of U, from the exact 3 x 3 matrix.
Used by content/quantum-mechanics/identical-particles/second-quantization.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/identical-particles/two-site-occupation.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 330
X0, X1, Y0, Y1 = 410, 610, 280, 36
U_MAX, E_MIN, E_MAX = 6.0, -3.0, 8.0


def px(u):
    return X0 + u / U_MAX * (X1 - X0)


def py(e):
    return Y0 - (e - E_MIN) / (E_MAX - E_MIN) * (Y0 - Y1)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def pair_of_sites(x, y, n1, n2, colour, square=False):
    """Two sites drawn as shelves, 50 px wide, with n1 and n2 particles on them."""
    for k, n in enumerate((n1, n2)):
        xs = x + 62 * k
        out.append(f'<path d="M{xs} {y}h50" stroke="{INK}" stroke-width="2"/>')
        for j in range(n):
            xc = xs + 25 + (j - (n - 1) / 2) * 18
            if square:
                out.append(f'<rect x="{xc - 7:g}" y="{y - 16}" width="14" height="14" fill="{colour}"/>')
            else:
                out.append(f'<circle cx="{xc:g}" cy="{y - 9}" r="7.5" fill="{colour}"/>')


# --- Left: states ---
out.append('<text x="10" y="20">two bosons: three states</text>')
for y, n1, n2 in ((60, 2, 0), (130, 1, 1), (200, 0, 2)):
    pair_of_sites(20, y, n1, n2, BLUE)
    energy = "0" if n1 == 1 else it("U")
    out.append(f'<text x="146" y="{y}">|{n1},{n2}&gt;</text>'
               f'<text x="205" y="{y}">interaction {energy}</text>')
for y in (68, 138):
    out.append(f'<path d="M160 {y}v40M156 {y + 6}l4 -6l4 6M156 {y + 34}l4 6l4 -6" fill="none" '
               f'stroke="{INK}"/><text x="174" y="{y + 25}">hopping −√2 {it("J")}</text>')
out.append(f'<path d="M10 228H330" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append('<text x="10" y="252">two fermions (same spin): one state</text>')
pair_of_sites(20, 290, 1, 1, RED, square=True)
out.append('<text x="146" y="290">|1,1&gt;</text><text x="205" y="290">no hopping</text>')

# --- Right: energies ---
out.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {Y1}V{Y0}H{X1}"/><path d="'
           + "".join(f"M{px(u):.1f} {Y0}v4" for u in range(0, 7, 2))
           + "".join(f"M{X0} {py(e):.1f}h-4" for e in range(-2, 9, 2)) + '"/></g>')
us = [i * U_MAX / 40 for i in range(41)]
curves = [(lambda u: u / 2 - sqrt(u * u / 4 + 4), ""), (lambda u: u, "8 4"),
          (lambda u: u / 2 + sqrt(u * u / 4 + 4), "2 3")]
for f, dash in curves:
    pts = " ".join(f"{px(u):.1f},{py(f(u)):.1f}" for u in us)
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.2"{style}/>')
out.append(f'<path d="M{X0} {py(0):.1f}H{X1}" stroke="{RED}" stroke-width="1.6"/>')
for u in (1, 3, 5):
    out.append(f'<rect x="{px(u) - 4:.1f}" y="{py(0) - 4:.1f}" width="8" height="8" fill="{RED}"/>')
out.append(f'<circle cx="{px(2):.1f}" cy="{py(1 - sqrt(5)):.1f}" r="5" fill="{BLUE}"/>')
for u in range(0, 7, 2):
    out.append(f'<text x="{px(u):.1f}" y="{Y0 + 18}" text-anchor="middle">{u}</text>')
for e in range(-2, 9, 2):
    out.append(f'<text x="{X0 - 8}" y="{py(e) + 4:.1f}" text-anchor="end">'
               f'{str(e).replace("-", "−")}</text>')
out.append(f'<text x="{(X0 + X1) / 2:g}" y="{Y0 + 38}" text-anchor="middle">interaction U / J</text><text transform="translate(376 {(Y0 + Y1) / 2:g}) rotate(-90)" '
           f'text-anchor="middle">energy E / J</text>')
out.append(f'<text x="{X0}" y="20">two-particle energies</text>')
for e, c, s in ((py(6.4), BLUE, "bosons"), (py(-.65), BLUE, "bosons,"), (py(-.65) + 15, BLUE, "lowest"),
                (py(.35), RED, "fermions")):
    out.append(f'<text x="{X1 + 7}" y="{e + 4:.1f}" fill="{c}">{s}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
