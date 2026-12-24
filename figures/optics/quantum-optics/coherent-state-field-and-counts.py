"""A coherent state of the field with mean photon number 9.

Left: phase space, with the noise disc (radius one standard deviation) displaced from the origin,
where the vacuum has the same disc. Middle: mean field at an antinode over two periods, in units of
twice the vacuum field, with a band of one standard deviation. Right: photon-number distribution,
Poisson, compared with one mode of thermal light of the same mean.
Used by content/optics/quantum-optics/coherent-states.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/quantum-optics/coherent-state-field-and-counts.py
"""
from math import cos, exp, factorial, pi, radians, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 290
ALPHA, PHI, SIGMA = 3.0, radians(40), 0.5         # |alpha|, phase, standard deviation


def poly(pts, tag, style):
    return f'<{tag} points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" {style}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: phase space ---
OX, OY, S = 38, 200, 44
ax, ay = OX + S * ALPHA * cos(PHI), OY - S * ALPHA * sin(PHI)
out.append(f'<path d="M{OX - 28} {OY}H{OX + 150}m-7 -4l7 4l-7 4M{OX} {OY + 28}V52m-4 7l4 -7l4 7" '
           f'fill="none" stroke="{INK}"/>')
out.append(f'<circle cx="{OX}" cy="{OY}" r="{S * SIGMA}" fill="{INK}" fill-opacity="0.12" stroke="{INK}" '
           f'stroke-dasharray="3 3"/>')
out.append(f'<path d="M{OX} {OY}L{ax:.1f} {ay:.1f}" stroke="{BLUE}" stroke-width="2"/>'
           f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="{S * SIGMA}" fill="{BLUE}" fill-opacity="0.25" stroke="{BLUE}" '
           f'stroke-width="1.8"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="2.5" fill="{BLUE}"/>')
out.append(f'<text x="{OX + 30}" y="{OY + 20}">vacuum</text>'
           f'<text x="{ax - 32:.0f}" y="{ay - 32:.0f}" fill="{BLUE}">coherent state</text>'
           f'<text x="{OX + 154}" y="{OY + 5}">X₁</text><text x="{OX}" y="44" text-anchor="middle">X₂</text>'
           f'<text x="102" y="{H - 14}" text-anchor="middle">quadratures</text>')

# --- Middle: field against time ---
A, B, MX, MY, SF = 262, 422, 160, 136, 22
ts = [i / 60 for i in range(61)]
mean = [ALPHA * cos(4 * pi * t - PHI) for t in ts]
band = [(A + MX * t, MY - SF * (m + SIGMA)) for t, m in zip(ts, mean)]
band += [(A + MX * t, MY - SF * (m - SIGMA)) for t, m in reversed(list(zip(ts, mean)))]
out.append(poly(band, "polygon", f'fill="{BLUE}" fill-opacity="0.25"'))
out.append(poly([(A + MX * t, MY - SF * m) for t, m in zip(ts, mean)], "polyline",
                f'fill="none" stroke="{BLUE}" stroke-width="2"'))
out.append(f'<path d="M{A} 48V{MY + 88}M{A} {MY}H{B + 6}' + "".join(f"M{A} {MY - SF * v}h-5" for v in (-3, 0, 3))
           + f'" fill="none" stroke="{INK}"/>')
for v in (-3, 0, 3):
    out.append(f'<text x="{A - 9}" y="{MY - SF * v + 5}" text-anchor="end">{str(v).replace("-", "−")}</text>')
out.append(f'<text x="{A + 80}" y="28" text-anchor="middle">field, with its noise</text>'
           f'<text x="{A + 80}" y="{H - 14}" text-anchor="middle">time</text>')

# --- Right: photon numbers ---
C, D, STEP, SP = 474, 224, 8.2, 1150
out.append(f'<path d="M{C - 5} 48V{D}H{C + 21.5 * STEP:.0f}' + "".join(f"M{C + STEP * n:.1f} {D}v5" for n in (0, 5, 10, 15, 20))
           + "".join(f"M{C - 5} {D - SP * p:.1f}h-5" for p in (0.05, 0.1)) + f'" fill="none" stroke="{INK}"/>')
for n in range(21):
    poisson, thermal = exp(-9) * 9 ** n / factorial(n), 9 ** n / 10 ** (n + 1)
    x = C + STEP * n
    out.append(f'<rect x="{x - 2.8:.1f}" y="{D - SP * poisson:.1f}" width="5.6" height="{SP * poisson:.1f}" '
               f'fill="{BLUE}" fill-opacity="0.6"/>'
               f'<circle cx="{x:.1f}" cy="{D - SP * thermal:.1f}" r="2.6" fill="{RED}"/>')
for n in (0, 10, 20):
    out.append(f'<text x="{C + STEP * n:.1f}" y="{D + 20}" text-anchor="middle">{n}</text>')
for p in ("0.05", "0.1"):
    out.append(f'<text x="{C - 13}" y="{D - SP * float(p) + 5:.1f}" text-anchor="end">{p}</text>')
out.append(f'<text x="{C + 80}" y="28" text-anchor="middle">probability</text>'
           f'<text x="{C + 80}" y="{H - 14}" text-anchor="middle">photon number</text>'
           f'<text x="{C + 14 * STEP:.0f}" y="86" fill="{BLUE}">coherent</text>'
           f'<text x="{C + 14.2 * STEP:.0f}" y="186" fill="{RED}">thermal</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
