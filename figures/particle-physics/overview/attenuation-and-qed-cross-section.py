"""Two faces of a cross section.

(a) A beam crossing a target with n scattering centres per unit volume, each of cross
    section sigma: the unscattered fraction falls as exp(-z / lambda), lambda = 1 / (n sigma).
    The dashed line is the thin-target approximation 1 - z / lambda, valid while z << lambda.
(b) The lowest-order QED cross section for e+ e- -> mu+ mu-, sigma = 4 pi alpha^2 / (3 s),
    converted with (hbar c)^2 = 0.3894 mb GeV^2, i.e. 86.86 nb / (s in GeV^2), drawn on
    log axes from sqrt(s) = 1 to 30 GeV (masses neglected, below the Z resonance).
Used by content/particle-physics/overview/cross-sections.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/particle-physics/overview/attenuation-and-qed-cross-section.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 340
ALPHA, HBARC2_NB = 1 / 137.036, 0.3894e6  # nb GeV^2
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


def axes(x0, x1, y0, y1, xlabel, ylabel, title):
    out.append(f'<path d="M {x0} {y0} L {x0} {y1} L {x1} {y1}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    text((x0 + x1) / 2, y1 + 40, xlabel, size=13)
    xm = x0 - 46
    text(xm, (y0 + y1) / 2, ylabel, size=13, extra=f' transform="rotate(-90 {xm} {(y0 + y1) / 2})"')
    text((x0 + x1) / 2, y0 - 10, title, size=13)


def tick(x, y, label, vertical):
    if vertical:
        out.append(f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y + 5}" stroke="{INK}"/>')
        text(x, y + 19, label)
    else:
        out.append(f'<line x1="{x - 5}" y1="{y:.1f}" x2="{x}" y2="{y:.1f}" stroke="{INK}"/>')
        text(x - 9, y + 4, label, anchor="end")


def path(pts, colour, dash=None):
    d = " ".join(f"{'M' if i == 0 else 'L'} {x:.1f} {y:.1f}" for i, (x, y) in enumerate(pts))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="2"{da}/>')


# (a) attenuation
x0, x1, y0, y1 = 90, 330, 40, 260
sx = lambda v: x0 + (x1 - x0) * v / 3.0
sy = lambda v: y1 - (y1 - y0) * v / 1.0
axes(x0, x1, y0, y1, "target thickness z / \u03bb", "unscattered fraction", "(a) beam through a target")
for v in (0, 1, 2, 3):
    tick(sx(v), y1, f"{v}", True)
for v in (0, 0.5, 1):
    tick(x0, sy(v), f"{v:g}", False)
path([(sx(3 * i / 40), sy(math.exp(-3 * i / 40))) for i in range(41)], BLUE)
path([(sx(0), sy(1)), (sx(1), sy(0))], OCHRE, "6 4")
out.append(f'<circle cx="{sx(1):.1f}" cy="{sy(math.exp(-1)):.1f}" r="4" fill="{RED}"/>')
text(sx(1.12), sy(math.exp(-1)) - 6, "1/e = 0.37 at z = \u03bb", RED, 12, "start")
text(sx(1.6), sy(0.17), "exp(\u2212n\u03c3z)", BLUE, 12, "start")
text(sx(1.06), sy(0.05), "1 \u2212 n\u03c3z (thin target)", OCHRE, 12, "start")

# (b) QED cross section, log-log
x0, x1, y0, y1 = 460, 690, 40, 260
lx0, lx1, ly0, ly1 = 0.0, math.log10(30), -2.0, 2.0
sx = lambda r: x0 + (x1 - x0) * (math.log10(r) - lx0) / (lx1 - lx0)
sy = lambda v: y1 - (y1 - y0) * (math.log10(v) - ly0) / (ly1 - ly0)
axes(x0, x1, y0, y1, "collision energy \u221as (GeV)", "\u03c3 (nb)", "(b) e\u207ae\u207b \u2192 \u03bc\u207a\u03bc\u207b, lowest order")
for r in (1, 3, 10, 30):
    tick(sx(r), y1, f"{r}", True)
for v, lab in ((0.01, "0.01"), (0.1, "0.1"), (1, "1"), (10, "10"), (100, "100")):
    tick(x0, sy(v), lab, False)
sig = lambda r: 4 * math.pi * ALPHA ** 2 / (3 * r * r) * HBARC2_NB
path([(sx(r), sy(sig(r))) for r in (1, 30)], GREEN)
out.append(f'<circle cx="{sx(10):.1f}" cy="{sy(sig(10)):.1f}" r="4" fill="{RED}"/>')
text(sx(10) + 8, sy(sig(10)) - 8, f"10 GeV: {sig(10):.2f} nb", RED, 12, "start")
text(sx(1.3), sy(4.5), f"1 GeV: {sig(1):.1f} nb", GREEN, 12, "start")
text(sx(2.2), sy(0.03), "slope \u22122: \u03c3 falls as 1/s", INK, 12, "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
