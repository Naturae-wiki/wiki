"""Mixing of two atomic orbitals, and the molecular-orbital level diagram of O2.

Left: the two eigenvalues of the 2x2 LCAO problem with zero overlap, in units of |beta|, against the
difference of the atomic energies; dashed lines are the atomic energies. Labels give the weight of the
lower atomic orbital in the bonding orbital. Right: valence levels of O2 (schematic heights, real order)
filled with twelve electrons.
Used by content/atomic-molecular-optical-physics/molecules/lcao-and-chemical-bonding.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/molecules/lcao-two-level-mixing.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 700, 340


def px(d):
    return 56 + d / 6 * 250


def py(e):
    return 152 - e / 3.6 * 118


def weight(d):
    """Share of the lower atomic orbital in the bonding orbital, for a splitting d in units of |beta|."""
    return (1 + d / sqrt(d * d + 4)) / 2


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<path d="M{px(0)} 34V270H{px(6)}' + "".join(f"M{px(k):.1f} 270v4" for k in range(7))
       + "".join(f"M{px(0)} {py(k):.1f}h-4" for k in range(-3, 4)) + '"/>',
       f'<path d="M{px(6)} {py(3):.1f}L{px(0)} {py(0):.1f}L{px(6)} {py(-3):.1f}" stroke-dasharray="5 4"/>']
for sign, color, extra in ((1, RED, ' stroke-dasharray="10 3"'), (-1, BLUE, "")):
    pts = " ".join(f"{px(d / 5):.1f},{py(sign * sqrt((d / 10) ** 2 + 1)):.1f}" for d in range(31))
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2"{extra}/>')
out.append("</g>")
for d in (0, 2, 5):
    y = py(-sqrt(d * d / 4 + 1))
    out.append(f'<circle cx="{px(d):.1f}" cy="{y:.1f}" r="4" fill="{BLUE}"/>'
               f'<text x="{px(d) + (6 if d == 0 else 0):.1f}" y="{y + 19:.1f}" fill="{BLUE}" '
               f'text-anchor="{"start" if d == 0 else "end"}">{100 * weight(d):.0f}%</text>')
    print(d, weight(d))
out.append(f'<text x="{px(.5):.1f}" y="{py(1.75):.1f}" fill="{RED}">antibonding</text>'
           f'<text x="{px(1.9):.1f}" y="{py(-2.55):.1f}" fill="{BLUE}" text-anchor="end">bonding</text>'
           f'<text x="{px(2.6):.1f}" y="{py(-.05):.1f}">thin dashes: atoms alone</text>')
out.append('<g text-anchor="middle">')
out += [f'<text x="{px(k):.1f}" y="288">{k}</text>' for k in range(7)]
out.append(f'<text x="{px(3)}" y="312">atomic energy difference / |β|</text>'
           f'<text transform="translate(16 152) rotate(-90)">energy from the mean / |β|</text></g>')
out.append('<g text-anchor="end">'
           + "".join(f'<text x="{px(0) - 8}" y="{py(k) + 4:.1f}">{str(k).replace("-", "−")}</text>'
                     for k in range(-3, 4)) + "</g>")

# --- Right: O2. Each level: row, column offsets of its orbitals, electrons, label, antibonding? ---
XL, XM, XR = 392, 500, 608
P, S = 118, 256                              # rows of the atomic 2p and 2s levels
LEVELS = [(44, (0,), 0, "σ* 2p", True, P),
          (80, (-17, 17), 2, "π* 2p", True, P),
          (150, (-17, 17), 4, "π 2p", False, P),
          (184, (0,), 2, "σ 2p", False, P),
          (238, (0,), 2, "σ* 2s", True, S),
          (276, (0,), 2, "σ 2s", False, S)]


def arrow(x, y, up):
    a, b, h = (y + 8, y - 9, 4) if up else (y - 9, y + 8, -4)
    return f"M{x} {a}V{b}l-3 {h}M{x} {b}l3 {h}"


lines, arrows, links, labels = [], [], [], []
for y, cols, n, label, anti, atom in LEVELS:
    color, dash = (RED, ' stroke-dasharray="6 2"') if anti else (BLUE, "")
    out.append('<path d="' + "".join(f"M{XM + c - 14} {y}h28" for c in cols)
               + f'" stroke="{color}" stroke-width="2.5"{dash}/>')
    edge = max(cols) + 14
    links.append(f"M{XL + 22} {atom}L{XM - edge} {y}M{XR - 22} {atom}L{XM + edge} {y}")
    for i in range(n):
        c = cols[i % len(cols)]
        arrows.append(arrow(XM + c + (-4 if i < len(cols) else 4), y, i < len(cols)))
    labels.append(f'<rect x="{XM - 27}" y="{y - 25}" width="54" height="15" fill="#fff"/>'
                  f'<text x="{XM}" y="{y - 14}" fill="{color}" text-anchor="middle">{label}</text>')
for x in (XL, XR):  # atomic levels
    lines += [f"M{x - 22} {P}h44M{x - 22} {S}h44"]
out.append(f'<path d="{"".join(links)}" fill="none" stroke="{INK}" stroke-width=".6" stroke-dasharray="2 3"/>'
           f'<path d="{"".join(lines)}" stroke="{INK}" stroke-width="2.5"/>'
           f'<path d="{"".join(arrows)}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
out += labels
out.append('<g text-anchor="middle">')
for x in (XL, XR):
    out.append(f'<text x="{x}" y="{P - 7}">2p (4 e⁻)</text><text x="{x}" y="{S - 7}">2s (2 e⁻)</text>'
               f'<text x="{x}" y="312">O atom</text>')
out.append(f'<text x="{XM}" y="312">O₂ molecule</text></g></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
