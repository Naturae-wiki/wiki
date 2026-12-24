"""The violet system of the molecule CN: levels, and the rotational lines of its 0-0 band.

Left: vibrational levels of the ground state X and of the excited state B, with the bands 0-0, 1-1
and 0-1 in emission (energies to scale, with a break between the two states). Right: position of
each rotational line of the 0-0 band against the line index m (Fortrat diagram); m = J + 1 in the
R branch and m = -J in the P branch, J being the rotational number of the lower state.
Used by content/atomic-molecular-optical-physics/molecules/electronic-spectra.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/molecules/cn-violet-band.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 720, 350
TE, WB, XB, WX, XX = 25752.0, 2163.9, 20.2, 2068.59, 13.087   # 1/cm
B1, B0 = 1.973 - .023 / 2, 1.8997 - .01736 / 2                # rotational constants for v = 0


def term(w, x, v):
    return w * (v + .5) - x * (v + .5) ** 2


NU0 = TE + term(WB, XB, 0) - term(WX, XX, 0)


def line(m):
    return NU0 + (B1 + B0) * m + (B1 - B0) * m * m


def ly(g, upper):
    """Left panel: energy above the minimum of the state (1/cm) -> pixel row."""
    return (152 if upper else 312) - g / 5600 * 104


def px(wn):
    return 400 + (wn - 25730) / 190 * 296


def py(m):
    return 170 - m / 62 * 136


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for upper, w, x, col, name in ((True, WB, XB, RED, "B"), (False, WX, XX, BLUE, "X")):
    for v in range(3):
        y = ly(term(w, x, v), upper)
        out.append(f'<path d="M60 {y:.1f}H270" stroke="{col}" stroke-width="2"/>'
                   f'<text x="278" y="{y + 4:.1f}" fill="{col}">v = {v}</text>')
    y = ly(term(w, x, 1), upper) + 4
    out.append(f'<text x="24" y="{y:.1f}" font-size="16" fill="{col}">{name}</text>')
for xc, vu, vl, lab, dash in ((100, 0, 0, "0–0", ""), (165, 1, 1, "1–1", ' stroke-dasharray="6 3"'),
                              (230, 0, 1, "0–1", ' stroke-dasharray="2 3"')):
    a, b = ly(term(WB, XB, vu), True), ly(term(WX, XX, vl), False)
    out.append(f'<path d="M{xc} {a:.1f}V{b - 5:.1f}" stroke="{INK}" stroke-width="1.6"{dash}/>'
               f'<path d="M{xc - 4} {b - 8:.1f}h8l-4 8z"/>'
               f'<rect x="{xc - 15}" y="172" width="30" height="17" fill="white"/>'
               f'<text x="{xc}" y="185" text-anchor="middle">{lab}</text>')
out.append('<path d="M44 176l12 -5M44 182l12 -5" stroke="#2b2724"/>'
           '<text x="165" y="340" text-anchor="middle">vibrational levels and bands</text>')

out.append(f'<path d="M400 34V306H696' + "".join(f"M{px(w):.1f} 306v4" for w in range(25750, 25920, 50))
           + "".join(f"M400 {py(m):.1f}h-4" for m in range(-60, 61, 20)) + f'" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{px(NU0):.1f} 34V306" stroke="{INK}" stroke-dasharray="1 3"/>')
head = NU0 - (B1 + B0) ** 2 / 4 / (B1 - B0)
out.append(f'<path d="M{px(head):.1f} 34V306" stroke="{GREEN}" stroke-dasharray="6 4" stroke-width="1.5"/>')
for m in range(-60, 27):
    if m > 0 and line(m) < 25918:
        out.append(f'<circle cx="{px(line(m)):.1f}" cy="{py(m):.1f}" r="2" fill="{BLUE}"/>')
    elif m < 0:
        out.append(f'<path d="M{px(line(m)) - 2:.1f} {py(m) - 2:.1f}h4v4h-4z" fill="{RED}"/>')
out.append(f'<text x="{px(25868):.1f}" y="{py(33):.1f}" text-anchor="middle" fill="{BLUE}">R branch</text>'
           f'<text x="{px(25868):.1f}" y="{py(-34):.1f}" text-anchor="middle" fill="{RED}">P branch</text>'
           f'<rect x="{px(head) + 4:.1f}" y="66" width="40" height="32" fill="white"/>'
           f'<text x="{px(head) + 5:.1f}" y="78" fill="{GREEN}">band</text><text x="{px(head) + 5:.1f}" y="92" fill="{GREEN}">head</text>'
           f'<text x="{px(NU0) + 5:.1f}" y="44">band origin</text>')
out.append('<g text-anchor="middle">' + "".join(f'<text x="{px(w):.1f}" y="323">{w}</text>' for w in range(25750, 25920, 50))
           + '<text x="548" y="342">wavenumber (cm⁻¹)</text>'
           '<text transform="translate(358 170) rotate(-90)">line index m</text></g><g text-anchor="end">'
           + "".join(f'<text x="393" y="{py(m) + 4:.1f}">{str(m).replace("-", "−")}</text>' for m in range(-60, 61, 20)) + "</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(NU0, head, B1, B0)
