"""Surveillance pyramid: how a count of reported cases relates to the number of infections.

Starting from 1,000 reported cases and the illustrative fractions of Gibbons et al., BMC Public Health 14:147 (2014),
90 % of infections symptomatic, 60 % of symptomatic people seeking care and 55 % of
care-seeking cases reported, the script works back to the number at each level. Bar widths
are proportional to the numbers; the fraction passing each step is written between levels.
Used by content/epidemiology-and-public-health/public-health/public-health-surveillance.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/epidemiology-and-public-health/public-health/surveillance-pyramid.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 300
REPORTED = 1000
# Fractions passing each step, from the base of the pyramid upwards.
STEPS = [("symptomatic", 0.90), ("seek care", 0.60), ("reported", 0.55)]

# Work back from the reported count to every level (base first).
counts = [REPORTED]
for _, f in reversed(STEPS):
    counts.insert(0, counts[0] / f)
names = ["All infections", "Symptomatic", "Sought care", "Reported"]
fills = [OCHRE, GREEN, BLUE, RED]

CX, MAXW, BAR_H, GAP, Y_BASE = 370, 380, 40, 22, 262
scale = MAXW / counts[0]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
for i, (name, n, fill) in enumerate(zip(names, counts, fills)):
    y = Y_BASE - BAR_H - i * (BAR_H + GAP)
    w = round(n * scale)
    x = CX - w // 2
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{BAR_H}" fill="{fill}" '
               f'fill-opacity="0.85" stroke="{INK}"/>')
    out.append(f'<text x="{CX}" y="{y + 26}" text-anchor="middle" fill="#ffffff" '
               f'font-weight="bold">{round(n):,}</text>')
    out.append(f'<text x="{CX + MAXW // 2 + 14}" y="{y + 26}">{name}</text>')
    if i < len(STEPS):
        label, f = STEPS[i]
        ya = y - GAP // 2 + 5
        out.append(f'<text x="{CX - MAXW // 2 - 12}" y="{ya}" text-anchor="end" '
                   f'font-style="italic">\u00d7 {f:.2f} {label}</text>')
total = counts[0] / REPORTED
out.append(f'<text x="{CX}" y="{Y_BASE + 26}" text-anchor="middle">infections = reported '
           f'\u00d7 {total:.2f}  (1 / (0.55 \u00d7 0.60 \u00d7 0.90))</text>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
