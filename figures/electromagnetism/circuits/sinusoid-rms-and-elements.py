"""A sinusoidal voltage with its square and RMS value; current and voltage in R, L and C.

Left: V(t) divided by its amplitude, its square, the mean of the square (1/2, computed as an
average over the samples) and the RMS level. Right: for the same current, the voltage across a
resistor, a coil and a capacitor, each divided by its own amplitude.
Used by content/electromagnetism/circuits/alternating-current.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/circuits/sinusoid-rms-and-elements.py
"""
from math import cos, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 720, 350
N = 72


def curve(f, x0, x1, yz, unit, color, dash="", width=2.2, turns=1.5):
    pts = " ".join(f"{x0 + (x1 - x0) * i / N:.1f},{yz - unit * f(2 * pi * turns * i / N):.1f}" for i in range(N + 1))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


mean_sq = sum(cos(2 * pi * i / 400) ** 2 for i in range(400)) / 400
rms = sqrt(mean_sq)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- Left ---
X0, X1, YZ, U = 48, 330, 185, 115
out.append(f'<path d="M{X0} {YZ - U - 12}V{YZ + U + 12}M{X0} {YZ}H{X1 + 10}" fill="none" stroke="{INK}"/>')
for v, s in ((1, "1"), (0.5, "0.5"), (0, "0"), (-1, "−1")):
    out.append(f'<path d="M{X0} {YZ - U * v}h-4" stroke="{INK}"/><text x="{X0 - 8}" y="{YZ - U * v + 5}" '
               f'text-anchor="end">{s}</text>')
out.append(f'<path d="M{X0} {YZ - U * rms:.1f}H{X1}" stroke="{INK}" stroke-dasharray="2 3"/>')
out.append(f'<path d="M{X0} {YZ - U * mean_sq:.1f}H{X1}" stroke="{BLUE}" stroke-dasharray="2 3"/>')
out.append(curve(cos, X0, X1, YZ, U, RED))
out.append(curve(lambda t: cos(t) ** 2, X0, X1, YZ, U, BLUE, "7 4"))
out.append(f'<text x="{X1 + 5}" y="{YZ - U * rms - 1:.1f}">RMS</text><text x="{X1 + 5}" y="{YZ - U * rms + 14:.1f}">{rms:.2f}</text>')
out.append(f'<text x="{X1 + 5}" y="{YZ - U * mean_sq + 8:.1f}" fill="{BLUE}">mean</text>')
T = (X1 - X0) / 1.5
yt = YZ + U + 14
out.append(f'<path d="M{X0} {yt}H{X0 + T:.0f}M{X0 + 6} {yt - 4}L{X0} {yt}l6 4M{X0 + T - 6:.0f} {yt - 4}l6 4l-6 4" '
           f'fill="none" stroke="{INK}"/><text x="{X0 + T / 2:.0f}" y="{yt + 18}" text-anchor="middle">one period T</text>')
out.append(f'<path d="M50 24h28" stroke="{RED}" stroke-width="2.2"/><text x="84" y="29">voltage</text>')
out.append(f'<path d="M165 24h28" stroke="{BLUE}" stroke-width="2.2" stroke-dasharray="7 4"/>'
           f'<text x="199" y="29">voltage squared</text>')
# --- Right ---
X0, X1, U = 480, 705, 34
out.append(f'<path d="M480 24h28" stroke="{INK}" stroke-width="1.6"/><text x="514" y="29">current</text>')
out.append(f'<path d="M590 24h28" stroke="{RED}" stroke-width="2.4" stroke-dasharray="7 4"/><text x="624" y="29">voltage</text>')
for k, (name, note, shift) in enumerate((("resistor", "in phase", 0), ("coil", "V leads", pi / 2),
                                         ("capacitor", "V lags", -pi / 2))):
    yz = 85 + 100 * k
    out.append(f'<path d="M{X0} {yz - 40}V{yz + 40}M{X0} {yz}H{X1}" fill="none" stroke="{INK}" stroke-opacity=".6"/>')
    out.append(curve(cos, X0, X1, yz, U, INK, width=1.6))
    out.append(curve(lambda t, s=shift: cos(t + s), X0, X1, yz, U, RED, "7 4", 2.4))
    out.append(f'<text x="{X0 - 10}" y="{yz - 3}" text-anchor="end">{name}</text>'
               f'<text x="{X0 - 10}" y="{yz + 15}" text-anchor="end">{note}</text>')
out.append(f'<text x="{X1}" y="341" text-anchor="end">time</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
