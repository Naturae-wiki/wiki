"""Two kinds of acoustic resonator.

(a) A Helmholtz resonator, with the plug of air in its neck and the equivalent mass on a spring.
(b) Pressure amplitude of the first three resonances of a pipe open at both ends, p ~ sin(n pi x/L),
and of a pipe closed at the right-hand end, p ~ sin((2n-1) pi x/(2L)).
Used by content/acoustics/acoustics/acoustic-resonators.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/acoustics/acoustics/helmholtz-and-pipe-resonances.py
"""
from math import pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 340


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


IT = ' font-style="italic"'


def curve(x0, y0, length, amp, m, sign):
    """Pressure sign * sin(m pi x / 2L) drawn along a pipe; m quarter waves fit in the pipe."""
    pts = " ".join(f"{x0 + length * i / 48:.1f},{y0 - sign * amp * sin(m * pi / 2 * i / 48):.1f}"
                   for i in range(49))
    dash = "" if sign > 0 else ' stroke-dasharray="5 4"'
    return f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2"{dash}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- (a) bottle: neck from y = 62 to 122, cavity below ---
out.append(text(10, 20, "(a) Helmholtz resonator", "start"))
out.append(f'<rect x="78" y="56" width="34" height="74" fill="{RED}" fill-opacity="0.25"/>')
out.append(f'<path d="M78 62V122H30V262H160V122H112V62" fill="none" stroke="{INK}" stroke-width="3"/>')
out.append(f'<path d="M95 72V112M91 79L95 72L99 79M91 105L95 112L99 105" fill="none" '
           f'stroke="{RED}" stroke-width="2"/>')
out.append(f'<path d="M60 56V130M56 56h8M56 130h8" fill="none" stroke="{INK}"/>')
out.append(text(51, 97, "L′", "end", extra=IT))
out.append(text(95, 48, "area S"))
out.append(text(95, 190, "volume V"))
out.append(text(95, 210, "(spring)"))
# equivalent oscillator: the mass sits at the height of the neck, the spring stands on the floor
out.append(f'<rect x="192" y="74" width="44" height="36" fill="{RED}" fill-opacity="0.25" '
           f'stroke="{RED}" stroke-width="2"/>')
n, top, bottom = 12, 118, 254
zig = "".join(f"L{214 + (12 if i % 2 else -12)} {top + (i + .5) * (bottom - top) / n:.1f}"
              for i in range(n))
out.append(f'<path d="M214 110V{top}{zig}L214 {bottom}V262M190 262H238" fill="none" '
           f'stroke="{INK}" stroke-width="2"/>')
out.append(text(214, 66, "mass"))
out.append(text(132, 290, "neck air = mass, cavity air = spring"))

# --- (b) pipes ---
out.append(text(290, 20, "(b) Pressure along a pipe", "start"))
AMP, LEN = 20, 150
for col, (x0, name, modes) in enumerate([(300, "open at both ends", (2, 4, 6)),
                                         (500, "closed at the right", (1, 3, 5))]):
    out.append(text(x0 + LEN / 2, 46, name))
    for row, m in enumerate(modes):
        y0 = 90 + 82 * row
        out.append(f'<path d="M{x0} {y0 - 25}H{x0 + LEN}M{x0} {y0 + 25}H{x0 + LEN}" '
                   f'stroke="{INK}" stroke-width="3"/>')
        out.append(f'<path d="M{x0} {y0}H{x0 + LEN}" stroke="{INK}" stroke-width="0.7"/>')
        if col:
            out.append(f'<path d="M{x0 + LEN} {y0 - 26.5}V{y0 + 26.5}" stroke="{INK}" stroke-width="5"/>')
        out += [curve(x0, y0, LEN, AMP, m, s) for s in (1, -1)]
        k = m // 2 if not col else m
        num = "c" if k == 1 else f"{k}c"
        out.append(text(x0 + LEN / 2, y0 + 43, f"f = {num}/{4 if col else 2}L", extra=IT))
out.append(text(490, 326, "solid and dashed: half a period apart"))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
