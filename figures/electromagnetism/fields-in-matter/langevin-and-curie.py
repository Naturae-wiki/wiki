"""Alignment of permanent moments in a field, and susceptibility against temperature.

Left: Langevin function coth x - 1/x (classical moments) and tanh x (spin one half) against
x = mB/kT, with their straight lines at the origin (Curie's law).
Right: Curie susceptibility mu0 N muB^2 / kT for N = 2e27 spins one half per cubic metre, and the
constant diamagnetic susceptibility of water, -9.05e-6.
Used by content/electromagnetism/fields-in-matter/diamagnetism-and-paramagnetism.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/fields-in-matter/langevin-and-curie.py
"""
from math import pi, tanh
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 700, 330
MU0, KB, MUB, N = 4e-7 * pi, 1.380649e-23, 9.2740101e-24, 2e27


def langevin(x):
    return 1 / tanh(x) - 1 / x if x > 1e-3 else x / 3


def curie(t):
    """Susceptibility of the salt, in units of 1e-5."""
    return MU0 * N * MUB ** 2 / (KB * t) * 1e5


def line(f, xs, to, color, dash="", width=2):
    pts = " ".join(f"{a:.1f},{b:.1f}" for a, b in (to(x, f(x)) for x in xs))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def left(x, y):
    return 62 + 42 * x, 275 - 215 * y


def right(t, chi):
    return 425 + 0.82 * t, 255 - 6.2 * chi


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# Left panel
out.append(f'<path d="M62 45V275H325M62 60H325" fill="none" stroke="{INK}" stroke-width="1"/>')
for x in range(7):
    out.append(text(left(x, 0)[0], 294, x))
for y in (0, 0.5, 1):
    out.append(f'<path d="M57 {left(0, y)[1]:.1f}h5" stroke="{INK}"/>' + text(52, left(0, y)[1] + 5, f"{y:g}", "end"))
xs = [i * 0.1 for i in range(61)]
out.append(line(langevin, xs, left, BLUE))
out.append(line(tanh, xs, left, RED, "7 4"))
out.append(line(lambda x: x / 3, (0, 3), left, INK, "2 3", 1.5))
out.append(line(lambda x: x, (0, 1), left, INK, "2 3", 1.5))
out.append(text(190, 90, "spin ½", "start", RED))
out.append(text(222, 156, "classical", "start", BLUE))
out.append(text(190, 318, f'{it("mB")} / {it("k")}<tspan font-size="10" dy="3">B</tspan><tspan dy="-3" font-style="italic">T</tspan>'))
out.append(text(62, 34, f'magnetization / maximum', "start"))
# Right panel: T from 0 to 300 K
out.append(f'<path d="M425 45V275M425 {right(0, 0)[1]:.0f}H680" fill="none" stroke="{INK}"/>')
for t in (100, 200, 300):
    a, b = right(t, 0)
    out.append(f'<path d="M{a:.0f} {b - 4:.0f}v4" stroke="{INK}"/>' + text(a, 294, t))
for chi in (0, 10, 20, 30):
    b = right(0, chi)[1]
    out.append(f'<path d="M420 {b:.0f}h5" stroke="{INK}"/>' + text(415, b + 5, chi, "end"))
out.append(line(curie, [48 + 6 * i for i in range(43)], right, BLUE))
out.append(line(lambda t: -0.905, (5, 300), right, RED, "7 4"))
out.append(text(515, 150, "paramagnetic salt", "start", BLUE))
out.append(text(515, 279, "water (diamagnetic)", "start", RED))
out.append(text(425, 34, "susceptibility, in units of 10⁻⁵", "start"))
out.append(text(550, 318, "temperature (K)"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
