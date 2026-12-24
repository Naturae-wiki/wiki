"""Masses of three isospin multiplets against the third component of isospin, I3.

Nucleons (I = 1/2), pions (I = 1) and Delta baryons (I = 3/2) on a common mass axis from 0 to
1400 MeV. Within each multiplet the members sit at almost the same height: on this scale the
splittings (1.3 MeV for the nucleon, 4.6 MeV for the pion) are thinner than the markers. The
charge of each member is Q = I3 + Y/2, with hypercharge Y = B for these non-strange hadrons;
the script checks this against the charges written on the labels.
Masses (MeV): proton 938.272, neutron 939.565, charged pion 139.570, neutral pion 134.977,
Delta 1232 (all four charge states), as given in the Wikipedia articles Nucleon, Pion and
Delta baryon.
Used by content/particle-physics/symmetries/particle-isospin.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/particle-physics/symmetries/isospin-multiplets.py
"""
from fractions import Fraction as F
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330
XL, XR, YB, YT = 90, 520, 290, 30       # plot area in pixels
M_MAX = 1400.0                           # MeV at the top of the axis
# name, baryon number, colour, marker, members as (I3, label, charge, mass in MeV)
MULTIPLETS = [
    ("Δ(1232), I = 3/2", 1, RED, "triangle",
     [(F(-3, 2), "Δ⁻", -1, 1232.0), (F(-1, 2), "Δ⁰", 0, 1232.0),
      (F(1, 2), "Δ⁺", 1, 1232.0), (F(3, 2), "Δ⁺⁺", 2, 1232.0)]),
    ("nucleon, I = 1/2", 1, BLUE, "circle",
     [(F(-1, 2), "n", 0, 939.565), (F(1, 2), "p", 1, 938.272)]),
    ("pion, I = 1", 0, GREEN, "square",
     [(F(-1), "π⁻", -1, 139.570), (F(0), "π⁰", 0, 134.977), (F(1), "π⁺", 1, 139.570)]),
]
for _, B, _, _, members in MULTIPLETS:
    for i3, _, q, _ in members:
        assert i3 + F(B, 2) == q          # Gell-Mann–Nishijima with Y = B


def xi(i3):
    return round(XL + (float(i3) + 2) / 4 * (XR - XL))


def ym(m):
    return round(YB - m / M_MAX * (YB - YT))


def marker(kind, x, y, c):
    if kind == "circle":
        return f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>'
    if kind == "square":
        return f'<rect x="{x - 5}" y="{y - 5}" width="11" height="11" fill="{c}"/>'
    return f'<polygon points="{x},{y - 7} {x - 6},{y + 5} {x + 6},{y + 5}" fill="{c}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
ticks = "".join(f"M{XL} {ym(m)}h-5" for m in range(0, 1401, 200))
ticks += "".join(f"M{xi(F(k, 2))} {YB}v5" for k in range(-3, 4))
out.append(f'<path d="M{XL} {YT}V{YB}H{XR}{ticks}" fill="none" stroke="{INK}"/>')
out.append('<g text-anchor="end">')
for m in range(0, 1401, 200):
    out.append(f'<text x="{XL - 8}" y="{ym(m) + 4}">{m}</text>')
out.append("</g>")
out.append('<g text-anchor="middle">')
names = {-3: "−3/2", -2: "−1", -1: "−1/2", 0: "0", 1: "1/2", 2: "1", 3: "3/2"}
for k in range(-3, 4):
    out.append(f'<text x="{xi(F(k, 2))}" y="{YB + 19}">{names[k]}</text>')
out.append(f'<text x="{(XL + XR) // 2}" y="{YB + 37}">third component of isospin, I₃</text>')
out.append(f'<text transform="translate(24 {(YB + YT) // 2}) rotate(-90)">mass (MeV)</text>')

for name, B, c, kind, members in MULTIPLETS:
    xs = [xi(i3) for i3, *_ in members]
    ys = [ym(m) for *_, m in members]
    out.append(f'<path d="M{min(xs)} {ys[0]}H{max(xs)}" stroke="{c}" stroke-width="2" '
               f'stroke-dasharray="5 4" fill="none"/>')
    for (i3, lab, q, m), x, y in zip(members, xs, ys):
        out.append(marker(kind, x, y, c))
        out.append(f'<text x="{x}" y="{y - 12}" fill="{c}">{lab}</text>')
out.append("</g>")

# Right-hand legend with the masses
ly = 60
for name, B, c, kind, members in MULTIPLETS:
    out.append(marker(kind, 540, ly - 4, c))
    out.append(f'<text x="552" y="{ly}" fill="{c}">{name}</text>')
    for i3, lab, q, m in members[::-1]:
        if name.startswith("Δ") and lab != "Δ⁺⁺":
            continue
        ly += 16
        txt = "all four 1232 MeV" if name.startswith("Δ") else f"{lab}: {m:.3f} MeV"
        out.append(f'<text x="552" y="{ly}" font-size="11">{txt}</text>')
    ly += 30
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
