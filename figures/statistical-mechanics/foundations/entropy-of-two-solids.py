"""Two Einstein solids in thermal contact: 30 and 60 oscillators sharing 90 energy quanta.

Left: entropies S/k = ln(number of microstates) of the solids and of the pair against the quanta
in the smaller solid A; at the maximum of the total the two slopes are equal and opposite. Right:
probability of each division of the energy, for this pair and for one 10 times larger.
Used by content/statistical-mechanics/foundations/boltzmann-entropy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/foundations/entropy-of-two-solids.py
"""
from math import exp, lgamma
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
Y0, Y1 = 250, 30
XA, XB, XC, XD = 54, 320, 400, 662   # left and right plot, first and last pixel column
S_MAX = 140


def ln_states(m, q):
    """Logarithm of the number of ways to put q quanta in m oscillators."""
    return lgamma(q + m) - lgamma(q + 1) - lgamma(m)


def sx(f):
    return XA + f * (XB - XA)


def sy(s):
    return Y0 - s / S_MAX * (Y0 - Y1)


def fx(f):
    return XC + f * (XD - XC)


def division(scale):
    """(fraction of the energy in A, probability / largest probability) for every division."""
    q = 90 * scale
    ln = [ln_states(30 * scale, a) + ln_states(60 * scale, q - a) for a in range(q + 1)]
    top = max(ln)
    return [(a / q, exp(v - top)) for a, v in enumerate(ln)]



out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
out.append(f'<path d="M{XA} {Y1}V{Y0}H{XB}M{XC} {Y1}V{Y0}H{XD}'
           + "".join(f"M{sx(q / 90):.1f} {Y0}v4" for q in (0, 30, 60, 90))
           + "".join(f"M{XA} {sy(s):.1f}h-4" for s in (0, 40, 80, 120))
           + "".join(f"M{fx(f / 4):.1f} {Y0}v4" for f in range(5)) + '"/>')
out.append(f'<path d="M{sx(1 / 3):.1f} {sy(119):.1f}V{Y0}M{fx(1 / 3):.1f} {Y1}V{Y0}" '
           f'stroke-dasharray="1 4"/>')
for f, color, style in ((lambda q: ln_states(30, q), BLUE, ' stroke-dasharray="8 4"'),
                        (lambda q: ln_states(60, 90 - q), GREEN, ' stroke-dasharray="2 4"'),
                        (lambda q: ln_states(30, q) + ln_states(60, 90 - q), RED, "")):
    pts = " ".join(f"{sx(q / 90):.1f},{sy(f(q)):.1f}" for q in range(0, 91, 2))
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2"{style}/>')
for scale, step, color, style in ((1, 1, BLUE, ' stroke-dasharray="8 4"'), (10, 5, RED, "")):
    pts = " ".join(f"{fx(f):.1f},{Y0 - p * (Y0 - Y1 - 10):.1f}" for f, p in division(scale)[::step])
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2"{style}/>')
out.append("</g>")
out.append(f'<circle cx="{sx(1 / 3):.1f}" cy="{sy(118.4):.1f}" r="4.5" fill="{RED}"/>')

out.append('<g text-anchor="middle">')
for q in (0, 30, 60, 90):
    out.append(f'<text x="{sx(q / 90):.1f}" y="{Y0 + 17}">{q}</text>')
for f in ("0", "0.25", "0.5", "0.75", "1"):
    out.append(f'<text x="{fx(float(f)):.1f}" y="{Y0 + 17}">{f}</text>')
out.append(f'<text x="{(XA + XB) / 2}" y="{Y0 + 38}">quanta in solid A (90 in all)</text>')
out.append(f'<text x="{(XC + XD) / 2}" y="{Y0 + 38}">fraction of the energy in A</text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) / 2}) rotate(-90)">'
           f'entropy S / k</text>')
out.append(f'<text transform="translate(386 {(Y0 + Y1) / 2}) rotate(-90)">'
           f'probability / its maximum</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for s in (0, 40, 80, 120):
    out.append(f'<text x="{XA - 8}" y="{sy(s) + 4:.1f}">{s}</text>')
out.append("</g>")
out.append(f'<text x="{sx(0.62):.1f}" y="{sy(122):.1f}" fill="{RED}">total</text>')
out.append(f'<text x="{sx(0.81):.1f}" y="{sy(47):.1f}" fill="{BLUE}">solid A</text>')
out.append(f'<text x="{sx(0.05):.1f}" y="{sy(80):.1f}" fill="{GREEN}">solid B</text>')
out.append(f'<text x="{fx(0.5):.1f}" y="66" fill="{BLUE}">30 + 60 oscillators</text>')
out.append(f'<text x="{fx(0.5):.1f}" y="82" fill="{BLUE}">(dashed)</text>')
out.append(f'<text x="{fx(0.5):.1f}" y="108" fill="{RED}">300 + 600</text>')
out.append(f'<text x="{fx(0.5):.1f}" y="124" fill="{RED}">oscillators (solid)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
