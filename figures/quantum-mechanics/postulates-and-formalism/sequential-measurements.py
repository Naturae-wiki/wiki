"""Sequences of spin measurements.

Left: probabilities of the outcomes when Z, then X, then Z are measured, starting from |0>.
Right: probability that a spin follows a measurement axis turned from up to down in N equal steps,
all outcomes being +1: cos^2(pi / 2N) to the power N.
Used by content/quantum-mechanics/postulates-and-formalism/quantum-measurement.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/postulates-and-formalism/sequential-measurements.py
"""
from math import cos, log10, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 720, 320


def path(d, colour=INK, width=1.0, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"{extra}/>'


def curve(pts, colour, width=2.0, dash=""):
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), colour, width, dash)


def text(x, y, s, colour=INK, anchor="middle", size=12):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

# --- left: tree ---
def box(x, y, s, colour):
    return (f'<rect x="{x - 24}" y="{y - 13}" width="48" height="26" rx="4" fill="white" '
            f'stroke="{colour}" stroke-width="1.6"/>' + text(x, y + 4, s, colour))


def link(xa, ya, xb, yb, p):
    xm, ym = (xa + xb) / 2, (ya + yb) / 2
    return (path(f"M{xa + 24} {ya}L{xb - 24} {yb}")
            + f'<rect x="{xm - 12:.0f}" y="{ym - 9:.0f}" width="24" height="17" fill="white"/>'
            + text(xm, ym + 4, p, size=11))


for x, s in ((40, "start"), (165, "measure X"), (300, "measure Z")):
    out.append(text(x, 24, s))
out.append(link(40, 155, 165, 95, "½") + link(40, 155, 165, 215, "½"))
for ya in (95, 215):
    out.append(link(165, ya, 300, ya - 30, "½") + link(165, ya, 300, ya + 30, "½"))
out.append(box(40, 155, "|0&gt;", INK))
out.append(box(165, 95, "X=+1", BLUE) + box(165, 215, "X=−1", RED))
for y, s in ((65, "+1"), (125, "−1"), (185, "+1"), (245, "−1")):
    out.append(box(300, y, f"Z={s}", INK) + text(332, y + 4, "¼", anchor="start"))
out.append(text(170, 295, "Z = −1 in half of the runs; never without the X step", size=11))

# --- right: many small steps ---
X0, X1, Y0, Y1 = 430, 700, 250, 50


def px(n):
    return X0 + log10(n) / 2 * (X1 - X0)


def py(p):
    return Y0 - p * (Y0 - Y1)


def follow(n):
    return cos(pi / (2 * n)) ** (2 * n)


out.append(path(f"M{X0} {Y1}V{Y0}H{X1}"))
out.append(path(f"M{X0} {py(1):.1f}H{X1}", INK, 1, "3 4"))
for n in (1, 2, 5, 10, 20, 50, 100):
    out.append(path(f"M{px(n):.1f} {Y0}v4") + text(px(n), Y0 + 18, n))
for p in (0, 0.5, 1):
    out.append(path(f"M{X0} {py(p):.1f}h-4") + text(X0 - 8, py(p) + 4, p, anchor="end"))
for n in (1, 2, 3, 4, 5, 7, 10, 14, 20, 30, 50, 70, 100):
    out.append(f'<circle cx="{px(n):.1f}" cy="{py(follow(n)):.1f}" r="3.8" fill="{BLUE}"/>')
out.append(text(px(10), 24, "probability that all N outcomes are +1"))
out.append(text(px(10) - 8, Y0 + 40, "number of steps N from 0° to 180°"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
