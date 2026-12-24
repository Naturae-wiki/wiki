"""Photoelectric effect: current against voltage, and stopping voltage against frequency.

Left: schematic current curves. Each vanishes at minus the stopping voltage of the page's data
(1.26 V for 436 nm, 1.81 V for 365 nm). The shape between there and saturation is a smooth
illustration, not a measurement: it depends on the geometry of the tube. Right: the five
stopping voltages of the page (illustrative data) with the least squares line; its slope is h/e.
Used by content/experimental-methods/modern-physics-laboratory/photoelectric-effect-experiment.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/modern-physics-laboratory/stopping-voltage-fit.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 350
C = 299792458.0
DATA = ((365.0, 1.81), (404.7, 1.44), (435.8, 1.26), (546.1, 0.67), (577.0, 0.56))   # nm, V
F = [C / (lam * 1e-9) / 1e14 for lam, _ in DATA]        # units of 1e14 Hz
V0 = [v for _, v in DATA]
fm, vm = sum(F) / len(F), sum(V0) / len(V0)
slope = sum((f - fm) * (v - vm) for f, v in zip(F, V0)) / sum((f - fm)**2 for f in F)
cut = vm - slope * fm
TOP, BOT = 40, 285


def text(x, y, s, anchor="middle", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def current(v, stop, sat):
    """Smooth illustrative curve: zero below -stop, saturating at sat."""
    if v <= -stop:
        return 0.0
    if v < 0:
        return sat * 0.75 * (1 + v / stop)**2
    return sat * (1 - 0.25 * exp(-6 * v / stop))


def ix(v):
    return 40 + (v + 2.5) / 5 * 265


def iy(i):
    return BOT - 25 - i / 2.4 * 210


def fx(f):
    return 395 + f / 9 * 265


def fy(v):
    return 40 + (2.2 - v) / 4.2 * 245


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- Left ---
out.append(text(172, 18, "Photocurrent"))
out.append(f'<path d="M40 {iy(0):.1f}H305M{ix(0):.1f} {TOP}V{iy(0):.1f}" stroke="{INK}"/>')
for v in range(-2, 3):
    out.append(f'<path d="M{ix(v):.1f} {iy(0):.1f}v4" stroke="{INK}"/>'
               + text(ix(v), iy(0) + 19, str(v).replace("-", "−")))
for stop, sat, color, dash in ((1.26, 2.0, BLUE, ""), (1.26, 1.0, BLUE, "7 4"),
                               (1.81, 0.55, RED, "2 4")):
    pts = " ".join(f"{ix(v):.1f},{iy(current(v, stop, sat)):.1f}"
                   for v in (-2.5 + i / 16 for i in range(81)))
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.3"{style}/>')
out.append(text(300, iy(2.0) - 8, "436 nm, bright", "end", BLUE))
out.append(text(300, iy(1.0) - 8, "436 nm, dim", "end", BLUE))
out.append(text(300, iy(0.55) + 18, "365 nm", "end", RED))
for stop, color, row in ((1.26, BLUE, 95), (1.81, RED, 125)):
    x = ix(-stop)
    out.append(f'<path d="M{x:.1f} {row}V{iy(0) - 3:.1f}" stroke="{color}" stroke-width="1"/>')
    out.append(text(x - 3 if stop > 1.5 else x, row - 7, f"−{stop:.2f} V", color=color))
out.append(text(172, 312, "collector voltage (V)"))
out.append(f'<text transform="translate(24 150) rotate(-90)" text-anchor="middle">'
           'current (arbitrary units)</text>')
# --- Right ---
out.append(text(528, 18, "Stopping voltage"))
out.append(f'<path d="M395 {TOP}V{BOT}M395 {fy(0):.1f}H660" stroke="{INK}"/>')
for v in (-2, -1, 0, 1, 2):
    out.append(f'<path d="M395 {fy(v):.1f}h-4" stroke="{INK}"/>'
               + text(387, fy(v) + 5, str(v).replace("-", "−"), "end"))
for f in (2, 4, 6, 8):
    out.append(f'<path d="M{fx(f):.1f} {fy(0):.1f}v4" stroke="{INK}"/>' + text(fx(f), fy(0) + 19, f))
f1, f0 = 8.8, -cut / slope
out.append(f'<path d="M{fx(f0):.1f} {fy(0):.1f}L{fx(f1):.1f} {fy(cut + slope * f1):.1f}" '
           f'stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<path d="M{fx(0):.1f} {fy(cut):.1f}L{fx(f0):.1f} {fy(0):.1f}" stroke="{BLUE}" '
           f'stroke-width="2" stroke-dasharray="6 4"/>')
for f, v in zip(F, V0):
    out.append(f'<circle cx="{fx(f):.1f}" cy="{fy(v):.1f}" r="4.5" fill="{RED}"/>')
out.append(text(405, 66, "slope = h/e", "start", BLUE)
           + text(405, 85, f"= {slope * 10:.2f} × 10⁻¹⁵ V s", "start", BLUE))
out.append(text(415, fy(cut) + 14, f"intercept −{-cut:.2f} V", "start", BLUE))
out.append(text(528, 312, "frequency f (10¹⁴ Hz)"))
out.append(f'<text transform="translate(360 165) rotate(-90)" text-anchor="middle">'
           'stopping voltage (V)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
