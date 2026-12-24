"""Inverting amplifier, and gain of an op-amp against frequency with and without feedback.

Right: single-pole op-amp with open-loop gain A = 1e5 and gain-bandwidth product fT = 1 MHz.
With a fraction b fed back, |G| = 1/sqrt((b + 1/A)^2 + (f/fT)^2); b = 0, 1/101 and 1/11.
Used by content/electromagnetism/electronics/operational-amplifiers.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electronics/op-amp-circuit-and-bandwidth.py
"""
from math import log10, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 720, 320
A, FT = 1e5, 1e6


def gain(f, b):
    return 1 / sqrt((b + 1 / A) ** 2 + (f / FT) ** 2)


def p(f, g):
    return 400 + 42 * log10(f), 265 - 40 * log10(g)


def text(x, y, s, anchor="middle", color=INK):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def sym(a, sub):
    return f'<tspan font-style="italic">{a}</tspan><tspan font-size="10" dy="3">{sub}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# Circuit
out.append(f'<g fill="none" stroke="{INK}" stroke-width="1.6">'
           '<path d="M33 150H60M60 142h48v16h-48zM108 150H180M180 125V235L275 180zM275 180H312"/>'
           '<path d="M140 150V85H180M180 77h48v16h-48zM228 85H292V180"/>'
           '<path d="M180 210H150V250M136 250h28M142 255h16M147 260h6"/>'
           '<circle cx="30" cy="150" r="3"/><circle cx="315" cy="180" r="3"/></g>')
out.append('<circle cx="140" cy="150" r="3"/><circle cx="292" cy="180" r="3"/>')
out.append(text(192, 155, "−") + text(192, 215, "+"))
out.append(text(84, 134, sym("R", "1")) + text(204, 68, sym("R", "2")))
out.append(text(30, 134, sym("V", "in")) + text(318, 204, sym("V", "out")))
out.append(f'<path d="M62 176H102M182 108H222" stroke="{BLUE}" stroke-width="1.6"/>'
           f'<path d="M110 176l-10 -5v10zM230 108l-10 -5v10z" fill="{BLUE}"/>')
out.append(text(84, 194, '<tspan font-style="italic">I</tspan>', "middle", BLUE))
out.append(text(246, 113, '<tspan font-style="italic">I</tspan>', "middle", BLUE))
out.append(text(134, 172, "0 V", "end", RED).replace('x="134" y="172" text-anchor="end"', 'x="146" y="172" text-anchor="start"'))
# Gain against frequency
out.append(f'<path d="M400 50V265H665" fill="none" stroke="{INK}"/>')
sup = "⁰¹²³⁴⁵⁶"
for k in range(0, 7, 2):
    x = p(10 ** k, 1)[0]
    out.append(f'<path d="M{x:.0f} 265v4" stroke="{INK}"/>' + text(x, 284, "1" if k == 0 else "10" + sup[k]))
for k in range(0, 6):
    y = p(1, 10 ** k)[1]
    out.append(f'<path d="M396 {y:.0f}h4" stroke="{INK}"/>' + text(391, y + 5, "1" if k == 0 else "10" + ("" if k == 1 else sup[k]), "end"))
for b, color, dash in ((0, INK, ""), (1 / 101, BLUE, ' stroke-dasharray="8 4"'), (1 / 11, RED, ' stroke-dasharray="2 4"')):
    pts = " ".join("%.1f,%.1f" % p(10 ** (j / 8), gain(10 ** (j / 8), b)) for j in range(49))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.2"{dash}/>')
out.append(text(490, 92, "op-amp alone", "start"))
out.append(text(406, 177, "feedback, gain 101", "start", BLUE) + text(406, 215, "feedback, gain 11", "start", RED))
out.append(text(400, 36, "gain, output / input") + text(530, 306, "frequency (Hz)"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
