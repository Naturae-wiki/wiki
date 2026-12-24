"""Left: a layered model of the determinants of health, from the individual at the centre to
society at the edge (after the model of Dahlgren and Whitehead, 1991; layers simplified).
Right: the population attributable fraction PAF = p (RR - 1) / (1 + p (RR - 1)) against the
prevalence p of an exposure, for three relative risks, with the page's worked example
(p = 0.2, RR = 3, PAF about 0.29) marked.
Used by content/epidemiology-and-public-health/public-health/determinants-of-health.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/epidemiology-and-public-health/public-health/determinants-layers-and-paf.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 300
CX, CY = 220, 250                     # centre of the half discs
RADII = [54, 92, 130, 168, 206]
LAYERS = ["age, sex, genes", "behaviour", "social and community networks",
          "living and working conditions", "socioeconomic, cultural and environmental conditions"]
FILLS = ["#e9d6b8", "#efe0c9", "#f4e9da", "#f7f0e6", "#fbf7f1"]
# right panel
PX0, PX1, PY0, PY1 = 486, 640, 250, 40   # plot box in pixels (x for p = 0..1, y for PAF = 0..1)
CURVES = [(1.5, BLUE, "6 4"), (3.0, RED, ""), (10.0, GREEN, "2 3")]
EXAMPLE = (0.2, 3.0)


def paf(p, rr):
    return p * (rr - 1) / (1 + p * (rr - 1))


def half_disc(r, fill):
    return (f'<path d="M{CX - r},{CY} A{r},{r} 0 0 1 {CX + r},{CY} Z" fill="{fill}" '
            f'stroke="{INK}" stroke-width="1.2"/>')


def text(x, y, s, size=12, anchor="middle", weight="normal", color=INK, extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}" fill="{color}"{extra}>{s}</text>')


def sx(p):
    return round(PX0 + p * (PX1 - PX0))


def sy(v):
    return round(PY0 - v * (PY0 - PY1))


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         f'font-family="Helvetica, Arial, sans-serif">']
parts.append(text(CX, 22, "Layers of determinants", 13, weight="bold"))
for r, fill in reversed(list(zip(RADII, FILLS))):
    parts.append(half_disc(r, fill))
parts.append(f'<line x1="{CX - RADII[-1] - 6}" y1="{CY}" x2="{CX + RADII[-1] + 6}" y2="{CY}" '
             f'stroke="{INK}" stroke-width="1.2"/>')
inner = [0] + RADII[:-1]
for r0, r1, label in zip(inner, RADII, LAYERS):
    y = CY - (r0 + r1) / 2 + 5 if r0 else CY - 14
    parts.append(text(CX, round(y), label, 11.5))
parts.append(text(CX, CY + 20, "inner: the individual · outer: society, more distal", 11, color=OCHRE,
                  weight="bold"))

# right panel: axes, ticks, curves
parts.append(text((PX0 + PX1) // 2, 22, "Attributable fraction", 13, weight="bold"))
parts.append(f'<polyline points="{PX0},{PY1} {PX0},{PY0} {PX1},{PY0}" fill="none" stroke="{INK}" '
             f'stroke-width="1.2"/>')
for t in (0, 0.5, 1):
    parts.append(f'<line x1="{sx(t)}" y1="{PY0}" x2="{sx(t)}" y2="{PY0 + 4}" stroke="{INK}"/>')
    parts.append(text(sx(t), PY0 + 17, f"{t:g}", 11))
    parts.append(f'<line x1="{PX0 - 4}" y1="{sy(t)}" x2="{PX0}" y2="{sy(t)}" stroke="{INK}"/>')
    parts.append(text(PX0 - 7, sy(t) + 4, f"{t:g}", 11, "end"))
parts.append(text((PX0 + PX1) // 2, PY0 + 34, "prevalence of exposure p", 11.5))
parts.append(text(PX0 - 28, (PY0 + PY1) // 2, "PAF", 11.5, extra=f' transform="rotate(-90 {PX0 - 28} {(PY0 + PY1) // 2})"'))
for rr, col, dash in CURVES:
    pts = " ".join(f"{sx(i / 50)},{sy(paf(i / 50, rr))}" for i in range(51))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    parts.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2"{d}/>')
    parts.append(text(PX1 + 4, sy(paf(1, rr)) + 4, f"RR = {rr:g}", 11, "start", color=col))
p, rr = EXAMPLE
ex, ey = sx(p), sy(paf(p, rr))
parts.append(f'<line x1="{ex}" y1="{PY0}" x2="{ex}" y2="{ey}" stroke="{INK}" stroke-width="0.8" '
             f'stroke-dasharray="2 2"/>')
parts.append(f'<circle cx="{ex}" cy="{ey}" r="4" fill="{RED}" stroke="white" stroke-width="1"/>')
parts.append(text(ex + 8, ey + 16, f"{paf(p, rr):.2f}", 11, "start", "bold", RED))
parts.append("</svg>")

out = Path(__file__).with_suffix(".svg")
out.write_text("".join(parts) + "\n")
print(out, out.stat().st_size, "bytes")
