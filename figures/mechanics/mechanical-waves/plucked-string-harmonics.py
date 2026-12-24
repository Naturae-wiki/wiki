"""Harmonics of a plucked string.

Left: a string plucked at L/5, its first three modes and their sum. Right: the size of each
harmonic, relative to the first, for a pluck at the midpoint and at L/5.
Used by content/mechanics/mechanical-waves/normal-modes-of-a-string.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/mechanical-waves/plucked-string-harmonics.py
"""
from math import hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i):
    """Italic symbol with a subscript."""
    return (f'{it(s)}<tspan font-size="9" dy="3">{i}</tspan><tspan dy="-3">\u200b</tspan>')


def text(x, y, s, color=INK, anchor="start"):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(pts, color=INK, width=2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 7 * ux, y1 - 7 * uy
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 3.5 * uy:.1f} {by + 3.5 * ux:.1f}'
               f'L{bx + 3.5 * uy:.1f} {by - 3.5 * ux:.1f}Z" fill="{color}"/>')


def coef(n, b):
    """Amplitude of mode n for a pluck of unit height at x = b L."""
    return 2 * sin(n * pi * b) / (n * n * pi * pi * b * (1 - b))


# --- Left: shape and modes ---
B, X0, LEN, YM, S = 0.2, 24, 280, 150, 92
xs = [i / 70 for i in range(71)]


def pt(x, y):
    return X0 + LEN * x, YM - S * y


path(f"M{X0} {YM}h{LEN}", INK, 0.7)
for n, color, dash in ((1, BLUE, "8 4"), (2, GREEN, "2 3"), (3, OCHRE, "9 3 2 3")):
    curve([pt(x, coef(n, B) * sin(n * pi * x)) for x in xs], color, 1.6, dash)
    path(f"M{30 + 96 * (n - 1)} 252h28", color, 1.6, dash)
    text(63 + 96 * (n - 1), 256, f'{it("n")} = {n}', color)
curve([pt(x, sum(coef(n, B) * sin(n * pi * x) for n in (1, 2, 3))) for x in xs], RED, 2.2)
curve([pt(0, 0), pt(B, 1), pt(1, 0)], INK, 1.2)
text(X0 + LEN * B + 6, YM - S - 5, f'plucked shape (thin), at {it("L")}/5')
path("M30 274h28", RED, 2.2)
text(63, 278, "sum of these three modes", RED)
text(X0, YM + 17, "0", INK, "middle")
text(X0 + LEN, YM + 17, it("L"), INK, "middle")

# --- Right: relative amplitudes ---
BX, BY, BH, STEP = 376, 226, 170, 33
path(f"M{BX} {BY - BH - 8}V{BY}H{BX + 8 * STEP + 6}")
for v in (0, 0.5, 1):
    path(f"M{BX} {BY - BH * v:.1f}h-4")
    text(BX - 7, BY - BH * v + 4, f"{v:g}", INK, "end")
for n in range(1, 9):
    x = BX + STEP * (n - 0.5) + 3
    text(x, BY + 17, str(n), INK, "middle")
    for b, dx, color, fill in ((0.5, -11, BLUE, BLUE), (0.2, 1, RED, "none")):
        h = BH * abs(coef(n, b) / coef(1, b))
        if h > 0.01:
            path(f"M{x + dx:.1f} {BY}v{-h:.1f}h10v{h:.1f}", color, 1.4, "", fill)
        else:
            text(x + dx + 5, BY - 4, "×", color, "middle")
text(BX + 4 * STEP, BY + 36, f'harmonic {it("n")}', INK, "middle")
text(BX - 20, 28, f'size of harmonic, |{sub("a", "n")}| / |{sub("a", "1")}|')
path("M470 66h10v10h-10z", BLUE, 1.4, "", BLUE)
text(487, 76, f'plucked at {it("L")}/2')
path("M470 86h10v10h-10z", RED, 1.4)
text(487, 96, f'plucked at {it("L")}/5')
text(470, 116, "×  harmonic absent")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
