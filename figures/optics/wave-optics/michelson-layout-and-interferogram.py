"""Michelson interferometer: the layout, and the output as one mirror is moved.

Left: light from the source is divided by a beam splitter, returns from the mirrors M1 and M2 and
is recombined towards the detector; the outgoing and returning beams are drawn side by side.
Right: computed output against mirror displacement l (path difference 2l), for a laser line at
633 nm and for a band with Gaussian spectrum centred on 550 nm, 100 nm wide at half maximum. The
band is Gaussian in wavenumber, so its visibility is exp(-(pi * 2l * D)^2 / (4 ln 2)),
where D is the full width at half maximum in wavenumber.
Used by content/optics/wave-optics/michelson-interferometer.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/wave-optics/michelson-layout-and-interferogram.py
"""
from math import cos, exp, log, pi
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 340


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def line(x1, y1, x2, y2, color, dash=""):
    """Horizontal or vertical beam with an arrowhead in the middle."""
    n = abs(x2 - x1) + abs(y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    mx, my = (x1 + x2) / 2 + 4 * ux, (y1 + y2) / 2 + 4 * uy
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}" stroke-width="2"{d}/>'
            f'<polygon fill="{color}" points="{mx:.1f},{my:.1f} '
            f'{mx - 9 * ux + 4 * uy:.1f},{my - 9 * uy + 4 * ux:.1f} '
            f'{mx - 9 * ux - 4 * uy:.1f},{my - 9 * uy - 4 * ux:.1f}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: layout. The splitter is the line y = SY + SX - x (from lower left to upper right). ---
SX, SY, G = 130, 190, 5                       # centre of the splitter; half the beam offset
M1Y, M2X, DETY = 60, 262, 290
out.append(line(48, SY, SX, SY, INK))
out.append(line(SX - G, SY + G - 5, SX - G, M1Y, RED))
out.append(line(SX + G, M1Y, SX + G, SY - 5, RED))
out.append(line(SX, SY - G, M2X, SY - G, BLUE, "7 4"))
out.append(line(M2X, SY + G, SX - 5, SY + G, BLUE, "7 4"))
out.append(line(SX + G, SY, SX + G, DETY, RED))
out.append(line(SX - G, SY + G, SX - G, DETY, BLUE, "7 4"))
out.append(f'<path d="M{SX - 32} {SY + 32}L{SX + 32} {SY - 32}" stroke="{INK}" stroke-width="3"/>')
out.append(f'<path d="M{SX - 28} {M1Y - 2}h56M{M2X + 2} {SY - 28}v56" stroke="{INK}" '
           f'stroke-width="5"/>')
out.append(f'<path d="M{SX + 42} {M1Y - 14}v28m-4 -7l4 7l4 -7m-8 -14l4 -7l4 7" stroke="{INK}" '
           f'fill="none"/>')
out.append(f'<rect x="8" y="{SY - 13}" width="40" height="26" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{SX - 22} {DETY + 2}h44a22 20 0 0 1 -44 0z" fill="none" stroke="{INK}"/>')
out.append(text(8, SY + 31, "source"))
out.append(text(SX + 30, DETY + 16, "detector"))
out.append(text(SX - 34, M1Y + 2, "M₁", "end"))
out.append(text(SX + 54, M1Y + 5, "moves by " + it("ℓ")))
out.append(text(M2X + 10, SY + 5, "M₂"))
out.append(text(SX + 24, SY + 54, "beam splitter"))
out.append(text(SX - 32, 122, it("L") + "₁", "start", RED))
out.append(text(SX + 60, SY - 15, it("L") + "₂", "start", BLUE))

# --- Right: output against displacement ---
X0, X1, LMAX = 366, 644, 1.6                  # plot columns; displacement range in micrometres


def px(v):
    return X0 + (v + LMAX) / (2 * LMAX) * (X1 - X0)


def laser(v):
    return (1 + cos(4 * pi * v / 0.633)) / 2


def band(v):
    fwhm = 0.1 / 0.55 ** 2                    # wavenumber width, 1/micrometre
    vis = exp(-(pi * 2 * v * fwhm) ** 2 / (4 * log(2)))
    return (1 + vis * cos(4 * pi * v / 0.55)) / 2


for f, base, color, name in [(laser, 142, RED, "laser, 633 nm"),
                             (band, 282, BLUE, "white band, 500 to 600 nm")]:
    top = base - 90
    ticks = "".join(f"M{px(v):.1f} {base}v4" for v in (-1, 0, 1))
    ticks += f"M{X0} {top}h-4M{X0} {(top + base) / 2}h-4M{X0} {base}h-4"
    out.append(f'<path d="M{X0} {top - 6}V{base}H{X1}{ticks}" stroke="{INK}" fill="none"/>')
    n = 320
    pts = " ".join(f"{px(v):.1f},{base - 90 * f(v):.1f}"
                   for v in (-LMAX + 2 * LMAX * i / n for i in range(n + 1)))
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="1.8" fill="none"/>')
    out.append(text((X0 + X1) / 2, top - 12, name, "middle", color))
    for v, s in [(top, "1"), ((top + base) / 2, "0.5"), (base, "0")]:
        out.append(text(X0 - 8, v + 4.5, s, "end"))
    for v in (-1, 0, 1):
        out.append(text(px(v), base + 18, str(v).replace("-", "−"), "middle"))
out.append(text((X0 + X1) / 2, 322, "mirror displacement (µm)", "middle"))
out.append('<text transform="translate(326 165) rotate(-90)" text-anchor="middle">'
           'output / input</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
