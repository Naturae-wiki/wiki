"""Spacetime diagram of a wire that is neutral in the laboratory.

Ions at rest at x = n a; electrons x = (n + 1/2) a + 0.4 ct, with the same spacing a at ct = 0.
The line ct = 0.4 x is the present of an observer moving at 0.4 c with the electrons. The events
where the world lines cross it are computed; spacing in x' is dx sqrt(1 - 0.16).
Used by content/electromagnetism/relativistic-electrodynamics/covariant-maxwell-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/relativistic-electrodynamics/neutral-wire-spacetime.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 390
B, S = 0.4, 58                  # speed of electrons and observer over c; pixels per unit length
X0, Y0, XMAX = 60, 300, 9.0     # pixel of the origin; right edge in units of the ion spacing
CT0, CT1 = -0.5, 4.2


def p(x, ct):
    return f"{X0 + S * x:.1f} {Y0 - S * ct:.1f}"


def text(x, y, s, anchor="start", color=INK):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
ions = "".join(f"M{p(n, CT0)}L{p(n, CT1)}" for n in range(1, 10))
electrons = ""
for n in range(-2, 9):
    a, b = CT0, CT1
    x = n + 0.5
    if x + B * a < 0:
        a = -x / B
    if x + B * b > XMAX:
        b = (XMAX - x) / B
    electrons += f"M{p(x + B * a, a)}L{p(x + B * b, b)}"
out.append(f'<path d="{ions}" stroke="{RED}" stroke-width="1.5"/>')
out.append(f'<path d="{electrons}" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="6 4"/>')
out.append(f'<path d="M{p(0, 0)}H{X0 + S * 9.4:.0f}M{p(0, CT0)}L{p(0, CT1 + 0.2)}" stroke="{INK}"/>')
out.append(f'<path d="M{p(0, 0)}L{p(9.4, 9.4 * B)}" stroke="{INK}" stroke-width="2.5"/>')
for ct in (0, B):               # laboratory present, then the observer's present
    for n in range(1, 10):
        out.append('<circle cx="%s" cy="%s" r="4.5" fill="%s"/>' % (*p(n, n * ct).split(), RED))
    for n in range(0, 9):
        x = (n + 0.5) / (1 - B * ct)
        if x < XMAX:
            out.append('<circle cx="%s" cy="%s" r="4.5" fill="#fff" stroke="%s" stroke-width="2"/>'
                       % (*p(x, x * ct).split(), BLUE))
out.append(text(X0, 40, "ct", "middle"))
out.append(text(X0 + S * 9.4 + 6, Y0 + 5, "x"))
out.append(text(X0 + S * 9.4 + 6, Y0 - S * 9.4 * B + 5, "x′"))
out.append(text(X0 + 8, 350, "ion (filled, solid line)", "start", RED))
out.append(text(X0 + 200, 350, "electron (open, dashed line)", "start", BLUE))
out.append(text(X0 + 8, 374, "horizontal axis: present of the laboratory;  thick line: present of the moving observer"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
