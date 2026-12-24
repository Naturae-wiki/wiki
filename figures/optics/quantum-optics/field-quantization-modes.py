"""One mode of the electromagnetic field in a cavity is a quantum harmonic oscillator.

Left: the standing-wave profiles sin(j pi z / L) of the first three modes of a cavity of length L
between two perfect mirrors. Right: the oscillator that any one of these modes is. The energy
U = omega^2 q^2 / 2 stored in the electric field, against the mode amplitude q in units of
sqrt(hbar / omega), with the allowed energies (n + 1/2) hbar omega; each level is drawn between
its classical turning points, q = +-sqrt(2n + 1), and n is the number of photons in the mode.
Used by content/optics/quantum-optics/field-quantization.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/quantum-optics/field-quantization-modes.py
"""
from math import pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
ZA, ZB = 60, 290             # left panel: pixel columns of the two mirrors
ROWS = (70, 140, 210)        # left panel: pixel row of the axis of each mode
AMP = 26                     # left panel: pixel amplitude of each profile
MODES = [(1, RED, ""), (2, BLUE, "7 4"), (3, GREEN, "2 4")]
QX0, QS = 505, 38            # right panel: pixel column of q = 0, pixels per unit of q
EY0, ES = 250, 44            # right panel: pixel row of U = 0, pixels per hbar*omega
N_MAX = 4                    # highest level drawn


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def profile(j, row):
    """Polyline of sin(j pi z / L) between the mirrors."""
    pts = []
    for i in range(0, 47):
        z = i / 46
        pts.append(f"{round(ZA + z * (ZB - ZA))},{round(row - AMP * sin(j * pi * z))}")
    return " ".join(pts)


def qx(q):
    return round(QX0 + QS * q)


def ey(u):
    return round(EY0 - ES * u)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       f'<g fill="none" stroke="{INK}">']

# --- Left: cavity and mode profiles ---
hatch = "".join(f"M{ZA} {y}l-8 8M{ZB} {y}l8 8" for y in range(30, 250, 12))
out.append(f'<path d="M{ZA} 28V252M{ZB} 28V252" stroke-width="3"/>')
out.append(f'<path d="{hatch}"/>')
for (j, color, dashes), row in zip(MODES, ROWS):
    out.append(f'<path d="M{ZA} {row}H{ZB}" stroke-width="0.6"/>')
    style = f' stroke-dasharray="{dashes}"' if dashes else ""
    out.append(f'<polyline points="{profile(j, row)}" stroke="{color}" stroke-width="2"{style}/>')

# --- Right: parabola and levels ---
q_edge = sqrt(2 * 5.1)
par = " ".join(f"{qx(q)},{ey(q * q / 2)}"
               for q in (-q_edge + i * q_edge / 30 for i in range(61)))
out.append(f'<polyline points="{par}" stroke-width="1.5"/>')
out.append(f'<path d="M{qx(-3.4)} {EY0}H{qx(3.4)}" stroke-width="0.6"/>')
for n in range(N_MAX + 1):
    turn = sqrt(2 * n + 1)
    out.append(f'<path d="M{qx(-turn)} {ey(n + 0.5)}H{qx(turn)}" stroke="{BLUE}" stroke-width="2"/>')
# spacing arrow between n = 2 and n = 3, and the zero-point energy
xa = qx(0)
out.append(f'<path d="M{xa} {ey(3.5) + 2}V{ey(2.5) - 2}M{xa - 3} {ey(3.5) + 8}L{xa} {ey(3.5) + 2}l3 6'
           f'M{xa - 3} {ey(2.5) - 8}L{xa} {ey(2.5) - 2}l3 -6" stroke="{RED}"/>')
out.append(f'<path d="M{xa} {ey(0.5) + 2}V{EY0}" stroke="{OCHRE}" stroke-dasharray="3 2"/>')
out.append("</g>")

# --- Text (no italics inside centred text: some renderers misplace them) ---
out.append('<g text-anchor="middle">')
out.append(f'<text x="{(ZA + ZB) // 2}" y="18">electric field of the first three modes</text>')
out.append(f'<text x="{ZA}" y="270">z = 0</text>')
out.append(f'<text x="{ZB}" y="270">z = L</text>')
out.append(f'<text x="{(ZA + ZB) // 2}" y="270">position between the mirrors</text>')
out.append(f'<text x="{QX0}" y="18">one mode: energy levels (n + ½) ħω</text>')
out.append(f'<text x="{QX0}" y="290">mode amplitude q in units of √(ħ/ω)</text>')
for q in (-3, -2, -1, 0, 1, 2, 3):
    out.append(f'<text x="{qx(q)}" y="{EY0 + 15}" font-size="10">{str(q).replace("-", "−")}</text>')
out.append("</g>")
for (j, color, _), row in zip(MODES, ROWS):
    out.append(f'<text x="{ZB + 14}" y="{row + 4}" fill="{color}">{it("j")} = {j}</text>')
for n in range(N_MAX + 1):
    out.append(f'<text x="{qx(sqrt(2 * n + 1)) + 6}" y="{ey(n + 0.5) + 4}" fill="{BLUE}">'
               f'{it("n")} = {n}</text>')
out.append(f'<text x="{xa + 6}" y="{ey(3.0) + 4}" fill="{RED}">{it("ħω")}</text>')
out.append(f'<text x="{xa + 6}" y="{ey(0.2) + 3}" fill="{OCHRE}" font-size="10">½ {it("ħω")}</text>')
out.append(f'<text x="{qx(-3.5)}" y="{ey(1.4)}" font-size="11">½ {it("ω²q²")}</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
