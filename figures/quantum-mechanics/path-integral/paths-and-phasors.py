"""Why the classical path dominates the sum over paths: free electron, 1 eV, T = 10 fs.

Left: the straight classical path and paths bent by A sin(pi t / T), whose action exceeds the
classical one by hbar (A / A1)^2 with A1 = (2/pi) sqrt(hbar T / m) = 0.685 nm. Right: running sum
of the arrows exp(i S / hbar) over this family, from very negative to very positive A.
Used by content/quantum-mechanics/path-integral/feynman-path-integral.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/path-integral/paths-and-phasors.py
"""
from cmath import exp as cexp
from math import atan2, cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 320
HBAR, M_E, EV = 1.054571817e-34, 9.1093837e-31, 1.602176634e-19
D = HBAR / M_E * 1e3                    # hbar/m in nm^2/fs
T, X = 10.0, sqrt(2 * EV / M_E) * 1e-5  # fs, nm
A1 = 2 / pi * sqrt(D * T)
Y0, Y1 = 262, 36


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def px(t):
    return 52 + t / T * 250


def py(x):
    return Y0 - (x + 0.6) / 7.2 * (Y0 - Y1)


def line(pts, colour, dash="", width=1.8):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<polyline points="{p}" stroke="{colour}" stroke-width="{width}"{style}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<g fill="none" stroke-linejoin="round">',
       f'<path stroke="{INK}" d="M52 {Y1}V{Y0}H302'
       + "".join(f"M{px(t):.1f} {Y0}v4" for t in (0, 5, 10))
       + "".join(f"M52 {py(x):.1f}h-4" for x in (0, 2, 4, 6)) + '"/>']
for a, c, dash, w in ((0, RED, "", 2.8), (1, BLUE, "7 4", 1.8), (-1, BLUE, "7 4", 1.8),
                      (3, GREEN, "2 3", 1.8), (-3, GREEN, "2 3", 1.8)):
    out.append(line([(px(t / 4), py(X * t / 40 + a * A1 * sin(pi * t / 40))) for t in range(41)],
                    c, dash, w))

# Running sum: midpoint rule in u = A / A1 from -8 to 8.
N, U = 3200, 8.0
du = 2 * U / N
z, sums = 0, [0]
for i in range(N):
    z += cexp(1j * (-U + (i + .5) * du) ** 2) * du
    sums.append(z)
OX, OY, SC = 425, 236, 118


def sx(z):
    return OX + SC * z.real, OY - SC * z.imag


def idx(u):
    return round((u + U) / du)


out.append(line([sx(s) for s in sums[idx(-5):idx(-3) + 1:8]], INK, "", .9))
out.append(line([sx(s) for s in sums[idx(3):idx(5) + 1:8]], INK, "", .9))
out.append(line([sx(s) for s in sums[idx(-3):idx(-1) + 1:20]], GREEN, "2 3", 2))
out.append(line([sx(s) for s in sums[idx(1):idx(3) + 1:20]], GREEN, "2 3", 2))
out.append(line([sx(s) for s in sums[idx(-1):idx(1) + 1:5]], BLUE, "", 3))
a, b = sx(0j), sx(sqrt(pi) * cexp(1j * pi / 4))  # exact limits of the full sum
th = atan2(b[1] - a[1], b[0] - a[0])
head = "".join(f"L{b[0] - 11 * cos(th + d):.1f} {b[1] - 11 * sin(th + d):.1f}M{b[0]:.1f} {b[1]:.1f}"
               for d in (.4, -.4))
out.append(f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}{head}" stroke="{RED}" '
           'stroke-width="2.2"/></g>')
m = sx(sums[idx(0)])
out.append(f'<circle cx="{m[0]:.1f}" cy="{m[1]:.1f}" r="4.5" fill="{RED}"/>')


def text(x, y, s, anchor="start", colour=INK):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{colour}">{s}</text>')


for t in (0, 5, 10):
    text(px(t), Y0 + 18, str(t), "middle")
for x in (0, 2, 4, 6):
    text(44, py(x) + 4, str(x), "end")
text(177, Y0 + 40, "time t (fs)", "middle")
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2:g}) rotate(-90)" text-anchor="middle">'
           f'position x (nm)</text>')
text(52, 20, "paths and their extra phase")
text(px(5.9), py(.95), "dotted: 9 rad", colour=GREEN)
text(px(5.9), py(.45), "dashed: 1 rad", colour=BLUE)
text(px(5.9), py(-.05), "solid: 0 (classical)", colour=RED)
text(370, 20, f"adding the arrows exp({it('iS')}/ħ), path by path")
text(m[0] + 9, m[1] + 16, "classical path", colour=RED)
text(480, 262, "thick: extra phase below 1 rad", colour=BLUE)
text(480, 280, "dotted: 1 to 9 rad", colour=GREEN)
text(480, 298, "arrow: the total", colour=RED)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
