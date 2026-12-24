"""Bremsstrahlung: the pulse from one passage by a nucleus, and the spectrum of a thick target.

Left: straight paths at impact parameters b and 2b, and the squared acceleration 1/(b^2 + v^2 t^2)^2
of each. Right: the electron loses energy in equal steps; each slice adds a flat spectrum up to the
energy it still has, and the sum tends to the straight line (K0 - eps).
Used by content/electromagnetism/radiation/bremsstrahlung.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/radiation/bremsstrahlung-pulses-and-thick-target.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 350
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def line(d, color=INK, w=2.0, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" {extra}/>')


def head(x, y, color=INK):
    """Arrowhead pointing right with its tip at (x, y)."""
    out.append(f'<polygon points="{x},{y} {x - 11},{y - 5} {x - 11},{y + 5}" fill="{color}"/>')


DASH = 'stroke-dasharray="7 4"'
# --- Left, top: the two paths ---
CX, B = 175, 24                                  # column of the nucleus; b in pixels
text(CX, 20, "two passages by a nucleus")
line(f"M40 {92 - B}H300", BLUE, 2.4)
head(310, 92 - B, BLUE)
line(f"M40 {92 - 2 * B}H300", RED, 2.2, DASH)
head(310, 92 - 2 * B, RED)
line(f"M{CX} 92V{92 - B}", INK, 1.2, 'stroke-dasharray="2 3"')
out.append(f'<circle cx="{CX}" cy="92" r="7" fill="{INK}"/>')
text(CX + 13, 97, "nucleus, charge Ze", "start")
text(CX - 8, 84, "b", "end")
# --- Left, bottom: pulses ---
Y0, Y1, SX = 290, 135, 26                        # base, peak of the first pulse, pixels per b/v
line(f"M40 {Y0}H310" + "".join(f"M{CX + SX * k} {Y0}v5" for k in (-4, -2, 0, 2, 4)), w=1.4)
for k in (-4, -2, 0, 2, 4):
    text(CX + SX * k, Y0 + 20, str(k).replace("-", "−"))
text(CX, Y0 + 42, "time, in units of b/v")
for d, col, extra in ((1, BLUE, ""), (2, RED, DASH)):
    pts = (i / 8 for i in range(-40, 41))
    line("M" + "L".join(f"{CX + SX * t:.1f} {Y0 - (Y0 - Y1) / (d * d + t * t) ** 2:.1f}" for t in pts), col, 2.4, extra)
text(CX + 24, 175, "at b", "start", BLUE)
text(CX + 48, 268, "at 2b", "start", RED)
text(42, 150, "radiated", "start")
text(42, 167, "power", "start")

# --- Right: thick target ---
X0, X1, YB, YT, N = 420, 670, 290, 70, 8         # N slices of equal energy loss
text(545, 20, "spectrum of a thick target")
step = (YB - YT) / N
for i in range(N):                               # slice i: electron energy K0 (1 - (i + 1/2) / N)
    w = (X1 - X0) * (1 - (i + 0.5) / N)
    out.append(f'<rect x="{X0}" y="{YB - (i + 1) * step:.1f}" width="{w:.1f}" height="{step:.1f}" '
               f'fill="{BLUE}" fill-opacity="{0.34 - 0.035 * i:.2f}" stroke="{BLUE}"/>')
line(f"M{X0} {YT}L{X1} {YB}", RED, 2.8)
line(f"M{X0} {YT - 14}V{YB}H{X1 + 14}", w=1.4)
text(X0 + 8, YB - step / 2 + 5, "first slice: full energy", "start")
text(X0 + 8, YT + 4.5 * step + 5, "later slices", "start")
text(545, 120, "sum of very thin", "start", RED)
text(545, 137, "slices", "start", RED)
text(X0, YB + 20, "0")
text(X1, YB + 20, "K₀ = eV")
text(545, YB + 42, "photon energy")
out.append('<text transform="translate(405 180) rotate(-90)" text-anchor="middle">radiated energy per interval</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
