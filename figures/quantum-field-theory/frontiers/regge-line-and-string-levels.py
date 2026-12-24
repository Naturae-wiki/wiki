"""Meson spins on a straight line, and the lowest levels of the closed bosonic string.

Left: J against M^2 for rho(770), a2(1320), rho3(1690), a4(1970) (masses from the PDG table in the
Python package `particle`), with a least-squares line. Right: alpha' m^2 / 4 = N - 1 and the number
of states, the square of the coefficient of q^N in prod (1 - q^n)^(-24).
Used by content/quantum-field-theory/frontiers/string-theory.md.

Run: python figures/quantum-field-theory/frontiers/regge-line-and-string-levels.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 300
MESONS = [(1, 0.77526, "ρ(770)"), (2, 1.3182, "a₂(1320)"), (3, 1.6888, "ρ₃(1690)"), (4, 1.967, "a₄(1970)")]
X0, X1, Y0, Y1 = 50, 310, 250, 40


def px(m2):
    return X0 + m2 / 4.6 * (X1 - X0)


def py(j):
    return Y0 - j / 4.6 * (Y0 - Y1)


def one_side(nmax):
    """States of one direction, level by level, for 24 transverse coordinates."""
    c = [1] + [0] * nmax
    for n in range(1, nmax + 1):
        for _ in range(24):
            for k in range(n, nmax + 1):
                c[k] += c[k - n]
    return c


m2 = [m * m for _, m, _ in MESONS]
js = [j for j, _, _ in MESONS]
a, b = sum(m2) / 4, sum(js) / 4
slope = sum((x - a) * (j - b) for x, j in zip(m2, js)) / sum((x - a) ** 2 for x in m2)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<path d="M{X0} {Y1 - 10}V{Y0}H{X1}' + "".join(f"M{px(k):.1f} {Y0}v4M{X0} {py(k):.1f}h-4" for k in range(5))
       + f'" fill="none" stroke="{INK}"/>',
       f'<path d="M{px(0):.1f} {py(b - slope * a):.1f}L{px(4.3):.1f} {py(b + slope * (4.3 - a)):.1f}" stroke="{BLUE}" stroke-width="1.6"/>']
for j, m, name in MESONS:
    out.append(f'<circle cx="{px(m * m):.1f}" cy="{py(j):.1f}" r="4.5" fill="{RED}"/>')
    out.append(f'<text x="{px(m * m) + 10:.1f}" y="{py(j) + 14:.1f}">{name}</text>')
for k in range(5):
    out.append(f'<text x="{px(k):.1f}" y="{Y0 + 18}" text-anchor="middle">{k}</text>')
    out.append(f'<text x="{X0 - 8}" y="{py(k) + 4:.1f}" text-anchor="end">{k}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 38}" text-anchor="middle">squared mass (GeV²)</text>')
out.append(f'<text transform="translate(18 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">spin J</text>')
out.append(f'<text x="{X0 + 12}" y="{Y1 + 4}" fill="{BLUE}">slope {slope:.2f} GeV⁻²</text>')
R0 = 415


def ey(e):
    return 205 - 55 * e


out.append(f'<path d="M{R0} 30V275' + "".join(f"M{R0} {ey(e)}h-4" for e in range(-1, 3)) + f'" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{R0} {ey(0)}h225" stroke="{INK}" stroke-dasharray="1 4"/>')
names = ["tachyon", "graviton and others", "massive", "massive"]
for n, c in enumerate(one_side(3)):
    e = n - 1
    col, dash = (BLUE, ' stroke-dasharray="7 4"') if e < 0 else (RED, "")
    out.append(f'<path d="M{R0 + 15} {ey(e)}h80" stroke="{col}" stroke-width="2.5"{dash}/>')
    out.append(f'<text x="{R0 + 105}" y="{ey(e) - 6}">{c * c} state{"s" if c > 1 else ""}</text>')
    out.append(f'<text x="{R0 + 105}" y="{ey(e) + 14}">{names[n]}</text>')
    out.append(f'<text x="{R0 - 8}" y="{ey(e) + 4}" text-anchor="end">{str(e).replace("-", "−")}</text>')
out.append(f'<text transform="translate({R0 - 38} 152) rotate(-90)" text-anchor="middle">α′m² / 4 = N − 1</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
