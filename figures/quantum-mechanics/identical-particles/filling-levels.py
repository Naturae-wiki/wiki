"""Ground state of N identical particles in a one-dimensional box, without interactions.

Left: ten bosons all share the level n = 1, while ten electrons fill the levels n = 1 to 5 in
pairs of opposite spin. Right: ground-state energy per particle against N, in units of E1.
Used by content/quantum-mechanics/identical-particles/pauli-exclusion-principle.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/identical-particles/filling-levels.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(points, color, dash="", width=2):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


Y0, Y1 = 262, 34


def ey(n):
    """Left panel: pixel row of the level with energy n^2 (in units of E1)."""
    return Y0 - (Y0 - Y1) * n * n / 38


def fermion_energy(n):
    """Ground-state energy, in units of E1, of n spin-1/2 fermions filling the levels in pairs."""
    return sum(((i // 2) + 1) ** 2 for i in range(n))


path(f"M52 {Y0}V{Y1}l-3 7M52 {Y1}l3 7")
vtext(16, 150, f'energy / E₁')
for n in range(1, 7):
    text(46, ey(n) + 4, n * n, "end")
    path(f"M70 {ey(n):.1f}h108M210 {ey(n):.1f}h108")
    text(326, ey(n) + 4, f'n = {n}', "start", INK, ' font-size="11"')
for i in range(10):
    out.append(f'<circle cx="{75.5 + 10.8 * i:.1f}" cy="{ey(1):.1f}" r="4.6" fill="{BLUE}"/>')
for n in range(1, 6):
    y = ey(n)
    path(f"M255 {y + 7:.1f}v-14l-3.5 5M255 {y - 7:.1f}l3.5 5M273 {y - 7:.1f}v14l-3.5 -5M273 {y + 7:.1f}l3.5 -5", RED, 2)
text(124, Y0 + 24, "10 bosons", "middle", BLUE)
text(264, Y0 + 24, "10 electrons", "middle", RED)
text(124, Y0 + 41, f'total 10 E₁', "middle", BLUE)
text(264, Y0 + 41, f'total {fermion_energy(10)} E₁', "middle", RED)

# --- Right: energy per particle ---


def px(n):
    return 440 + 218 * n / 10.5


def py(e):
    return Y0 - (Y0 - Y1) * e / 12


path(f"M440 {Y1}V{Y0}H662" + "".join(f"M{px(n):.1f} {Y0}v4" for n in range(1, 11))
     + "".join(f"M440 {py(e):.1f}h-4" for e in range(0, 13, 2)))
for n in range(1, 11):
    text(px(n), Y0 + 17, n)
for e in range(0, 13, 2):
    text(432, py(e) + 4, e, "end")
text(551, Y0 + 38, f'number of particles N')
vtext(402, 150, f'energy per particle / E₁')
curve([(px(n), py(fermion_energy(n) / n)) for n in range(1, 11)], RED, "", 1.2)
curve([(px(n), py(1)) for n in range(1, 11)], BLUE, "5 4", 1.2)
for n in range(1, 11):
    x, y = px(n), py(fermion_energy(n) / n)
    out.append(f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{RED}"/>')
    out.append(f'<circle cx="{x:.1f}" cy="{py(1):.1f}" r="4" fill="{BLUE}"/>')
text(px(7) - 6, py(7.4), "electrons", "end", RED)
text(px(8), py(1) - 10, "bosons", "middle", BLUE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
