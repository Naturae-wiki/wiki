"""RC low-pass response and aliasing of a sampled cosine.

Left: |H| = 1/sqrt(1 + (f/fc)^2) for R = 16 kohm, C = 1 uF, with the 2 Hz signal and 995 Hz hum.
Right: a 9 Hz cosine sampled at 10 Hz coincides at the samples with a 1 Hz cosine.
Used by content/experimental-methods/instrumentation/signals-and-signal-processing.md.
Writes a small hand-built SVG next to this script.
"""
from math import cos, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 310
FC = 1 / (2 * pi * 16e3 * 1e-6)
gain = lambda f: 1 / sqrt(1 + (f / FC) ** 2)
X = lambda f: 66 + 58 * (log10(f) + 1)               # 0.1 Hz to 10 kHz
Y = lambda g: 50 - 66 * log10(g)                     # 1 down to 0.001

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
     f'<g fill="none" stroke="{INK}"><path d="M66 36V{Y(1e-3)}H{X(1e4)}'
     + "".join(f"M{X(10 ** k):.0f} {Y(1e-3)}v4" for k in range(-1, 5))
     + "".join(f"M66 {Y(10 ** -k):.0f}h-4" for k in range(4)) + '"/>',
     f'<path d="M{X(FC):.1f} {Y(1e-3)}V{Y(gain(FC)):.1f}H66" stroke-dasharray="2 4"/>',
     '<polyline stroke-width="2.2" points="'
     + " ".join(f"{X(10 ** (k / 10)):.1f},{Y(gain(10 ** (k / 10))):.1f}" for k in range(-10, 41)) + '"/></g>']
o.append(f'<circle cx="{X(2):.1f}" cy="{Y(gain(2)):.1f}" r="5" fill="{BLUE}"/>'
         f'<text x="{X(2):.0f}" y="38" text-anchor="middle" fill="{BLUE}">signal, 2 Hz</text>'
         f'<rect x="{X(995) - 5:.1f}" y="{Y(gain(995)) - 5:.1f}" width="10" height="10" fill="{RED}"/>'
         f'<text x="{X(995) - 4:.0f}" y="{Y(gain(995)) - 32:.0f}" fill="{RED}">motor,</text>'
         f'<text x="{X(995) - 4:.0f}" y="{Y(gain(995)) - 15:.0f}" fill="{RED}">995 Hz</text>'
         f'<text x="{X(FC) + 6:.0f}" y="238">cut-off 9.9 Hz</text>')
o.append('<g text-anchor="middle">')
o += [f'<text x="{X(f):.0f}" y="{Y(1e-3) + 19:.0f}">{lab}</text>'
      for f, lab in ((.1, "0.1"), (1, "1"), (10, "10"), (100, "100"), (1e3, "1000"), (1e4, "10⁴"))]
o.append('<text x="211" y="294">frequency, Hz</text>'
         '<text transform="translate(16 150) rotate(-90)">amplitude factor</text></g>')
o += [f'<text x="58" y="{Y(10 ** -k) + 5:.0f}" text-anchor="end">{lab}</text>'
      for k, lab in enumerate(("1", "0.1", "0.01", "10⁻³"))]

U = lambda t: 410 + 232 * t                          # one second
V = lambda v: 150 - 78 * v
curve = lambda f, n: " ".join(f"{U(i / n):.1f},{V(cos(2 * pi * f * i / n)):.1f}" for i in range(n + 1))
o.append(f'<path d="M410 60V248H642M410 150h232" fill="none" stroke="{INK}" stroke-width="0.8"/>'
         f'<polyline points="{curve(9, 216)}" fill="none" stroke="{INK}" stroke-width="1.1"/>'
         f'<polyline points="{curve(1, 50)}" fill="none" stroke="{RED}" stroke-width="2.4" stroke-dasharray="7 4"/>')
o += [f'<circle cx="{U(n / 10):.1f}" cy="{V(cos(2 * pi * .9 * n)):.1f}" r="5" fill="{BLUE}"/>' for n in range(11)]
o.append(f'<path d="M412 20h24" stroke="{INK}" stroke-width="1.1"/><text x="442" y="25">9 Hz</text>'
         f'<path d="M488 20h26" stroke="{RED}" stroke-width="2.4" stroke-dasharray="7 4"/><text x="520" y="25">1 Hz</text>'
         f'<circle cx="570" cy="20" r="5" fill="{BLUE}"/><text x="581" y="25">samples</text>'
         '<g text-anchor="middle"><text x="410" y="267">0</text><text x="526" y="267">0.5</text>'
         '<text x="642" y="267">1</text><text x="526" y="294">time, s</text></g></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
