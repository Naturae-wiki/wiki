"""Random scatter averages out, a bias does not.

Left: twelve simulated readings of each of two instruments, as errors (reading minus true value).
A scatters widely about the truth (standard deviation 1, no bias); B is tight but shifted
(standard deviation 0.25, bias 0.5). Right: root-mean-square error of the mean of n readings,
sqrt(b^2 + sigma^2/n), on logarithmic scales.
Used by content/experimental-methods/measurement-and-uncertainty/random-and-systematic-errors.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
import random
from math import log10, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 320
A, B = (1.0, 0.0), (0.25, 0.5)  # (sigma, bias)
rng = random.Random(4)


def rms(inst, n):
    sigma, bias = inst
    return sqrt(bias**2 + sigma**2 / n)


def ex(v):
    """Left panel: error -> column."""
    return 150 + v * 50


def nx(n):
    """Right panel: number of readings -> column."""
    return 370 + log10(n) / 3 * 265


def ry(r):
    """Right panel: rms error -> row (0.03 to 1.5, logarithmic)."""
    return 262 - log10(r / 0.03) / log10(1.5 / 0.03) * 222


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: readings ---
o.append(f'<path d="M20 262H280{"".join(f"M{ex(v):.0f} 262v5" for v in (-2, -1, 0, 1, 2))}" '
         f'stroke="{INK}" fill="none"/>')
o.append(f'<path d="M{ex(0)} 40V262" stroke="{INK}" stroke-dasharray="2 4"/>')
o.append(f'<text x="{ex(0)}" y="30" text-anchor="middle">true value</text>')
for inst, color, top, name in ((A, RED, 88, "A"), (B, BLUE, 188, "B")):
    sigma, bias = inst
    readings = [rng.gauss(bias, sigma) for _ in range(12)]
    for i, v in enumerate(readings):
        y = top + 8 * (i % 5) - 16
        if name == "A":
            o.append(f'<circle cx="{ex(v):.1f}" cy="{y}" r="4" fill="{color}"/>')
        else:
            o.append(f'<rect x="{ex(v) - 3.5:.1f}" y="{y - 3.5}" width="7" height="7" '
                     f'fill="{color}"/>')
    o.append(f'<path d="M{ex(bias):.1f} {top - 26}v54" stroke="{color}" stroke-width="2"/>')
    o.append(f'<text x="22" y="{top - 28}" fill="{color}" font-weight="bold">{name}</text>')
o.append(f'<path d="M{ex(0)} 228H{ex(0.5)}M{ex(0.5) - 6} 224l6 4l-6 4" stroke="{BLUE}" '
         f'fill="none" stroke-width="1.5"/>')
o.append(f'<text x="{ex(0.5) + 8}" y="233" fill="{BLUE}">bias of B</text>')
for v in (-2, -1, 0, 1, 2):
    o.append(f'<text x="{ex(v):.0f}" y="282" text-anchor="middle">{str(v).replace("-", "−")}</text>')
o.append('<text x="150" y="306" text-anchor="middle">error of one reading</text>')
# --- right: rms error of the mean ---
o.append(f'<path d="M370 {ry(1.5):.1f}V262H635{"".join(f"M{nx(10**i):.1f} 262v5" for i in range(4))}'
         f'{"".join(f"M370 {ry(r):.1f}h-5" for r in (0.03, 0.1, 0.3, 1))}" stroke="{INK}" '
         f'fill="none"/>')
for inst, color, dash in ((A, RED, ""), (B, BLUE, ' stroke-dasharray="8 4"')):
    pts = " ".join(f"{nx(10**(i / 10)):.1f},{ry(rms(inst, 10**(i / 10))):.1f}" for i in range(31))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.2"{dash}/>')
for i in range(4):
    o.append(f'<text x="{nx(10**i):.1f}" y="282" text-anchor="middle">{10**i}</text>')
for r in (0.03, 0.1, 0.3, 1):
    o.append(f'<text x="361" y="{ry(r) + 5:.1f}" text-anchor="end">{r:g}</text>')
o.append('<text x="502" y="306" text-anchor="middle">number of readings averaged, n</text>')
o.append('<text transform="translate(318 151) rotate(-90)" text-anchor="middle">'
         'rms error of the mean</text>')
o.append(f'<text x="632" y="{ry(0.5) - 9:.1f}" text-anchor="end" fill="{BLUE}">'
         'B: stops at its bias</text>')
o.append(f'<text x="{nx(30) - 8:.1f}" y="{ry(0.13):.1f}" text-anchor="end" fill="{RED}">'
         'A: falls as 1/√n</text>')
o.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
