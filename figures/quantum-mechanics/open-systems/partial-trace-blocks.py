"""Partial trace of a two-qubit density matrix.

Left: the 4 x 4 matrix of the worked example, (|00> + |01> + |11>)/sqrt(3), in units of 1/3. The
trace of each 2 x 2 block gives an entry of rho_A; the sum of the two diagonal blocks is rho_B.
Right: purity of the reduced state of cos(theta)|00> + sin(theta)|11>.
Used by content/quantum-mechanics/open-systems/partial-trace.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/open-systems/partial-trace-blocks.py
"""
from math import cos, pi, sin, sqrt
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


def sub(s):
    """Subscript, returning to the baseline afterwards."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">\u200b</tspan>'


PSI = (1, 1, 0, 1)  # amplitudes on 00, 01, 10, 11, times sqrt(3)
RHO = [[a * b for b in PSI] for a in PSI]
RHO_A = [[sum(RHO[2 * i + b][2 * j + b] for b in (0, 1)) for j in (0, 1)] for i in (0, 1)]
RHO_B = [[sum(RHO[2 * a + i][2 * a + j] for a in (0, 1)) for j in (0, 1)] for i in (0, 1)]
STYLES = [[(RED, ""), (BLUE, "6 3")], [(GREEN, "2 3"), (INK, "9 3 2 3")]]
X, Y, C = 48, 62, 36  # corner of the big matrix and cell size
LABELS = ("00", "01", "10", "11")

text(X + 2 * C, 18, f'3 ρ, rows and columns ab')
for i in range(4):
    text(X - 10, Y + C * i + 23, LABELS[i], "end", INK, ' font-size="11"')
    text(X + C * i + 18, Y - 10, LABELS[i], "middle", INK, ' font-size="11"')
    for j in range(4):
        color = STYLES[i // 2][j // 2][0]
        if i % 2 == j % 2:  # entries kept by the trace over B
            out.append(f'<rect x="{X + C * j + 5}" y="{Y + C * i + 5}" width="26" height="26" '
                       f'fill="#ece6dc" stroke="none"/>')
        weight = ' font-weight="bold"' if i % 2 == j % 2 else ""
        text(X + C * j + 18, Y + C * i + 23, RHO[i][j], "middle", color, ' font-size="14"' + weight)
for i in (0, 1):
    for j in (0, 1):
        color, dash = STYLES[i][j]
        path(f"M{X + 72 * j + 2} {Y + 72 * i + 2}h68v68h-68z", color, 2, dash)


def small(x, y, m, name, styled):
    text(x + 20, y - 10, name, "start")
    for i in (0, 1):
        for j in (0, 1):
            color, dash = STYLES[i][j] if styled else (INK, "")
            path(f"M{x + 36 * j + 2} {y + 36 * i + 2}h32v32h-32z", color, 1.8 if styled else 1, dash)
            text(x + 36 * j + 18, y + 36 * i + 23, m[i][j], "middle", color, ' font-size="14"')


path("M200 98h42l-7 -4M242 98l-7 4M200 206h42l-7 -4M242 206l-7 4")
small(256, 62, RHO_A, f'3 ρ{sub("A")}', True)
small(256, 170, RHO_B, f'3 ρ{sub("B")}', False)
text(X - 30, 268, f'ρ{sub("A")}: trace of each outlined block (shaded cells)', "start", INK, ' font-size="11.5"')
text(X - 30, 290, f'ρ{sub("B")}: sum of the two diagonal blocks', "start", INK, ' font-size="11.5"')

# --- Right: purity ---


def px(deg):
    return 425 + 235 * deg / 90


def py(p):
    return 262 - 215 * p


path("M425 40V262H660" + "".join(f"M{px(d):.1f} 262v4" for d in range(0, 91, 15))
     + "".join(f"M425 {py(p / 4):.1f}h-4" for p in range(5)))
for d in range(0, 91, 15):
    text(px(d), 279, f"{d}°")
for p in range(5):
    text(417, py(p / 4) + 4, f"{p / 4:g}", "end")
text(542, 302, f'mixing angle θ')
vtext(380, 150, "purity")
path(f"M425 {py(1):.1f}H660", INK, 1.5, "6 4")
curve([(px(d), py(cos(d * pi / 180) ** 4 + sin(d * pi / 180) ** 4)) for d in range(0, 91, 3)], RED)
out.append(f'<circle cx="{px(45):.1f}" cy="{py(0.5):.1f}" r="4.5" fill="{RED}"/>')
text(px(45), py(1) - 8, "the pair as a whole")
text(px(45), py(0.5) + 20, "one member of the pair", "middle", RED)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
