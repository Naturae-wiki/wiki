"""Quantum teleportation: circuit of the protocol and fidelity with a noisy pair.

Left: Alice holds the input qubit C and half A of a Bell pair, Bob holds B. Right: average
fidelity (1 + w)/2 when the pair is a Werner state with Bell-state fraction w, against the best
value 2/3 without entanglement.
Used by content/quantum-mechanics/quantum-information-and-computation/quantum-teleportation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/quantum-information-and-computation/teleportation-circuit.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(points, color, dash="", width=2):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def dot(x, y, color):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>')


def rect(x, y, w, h, color=INK, fill="white", dash=""):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
               f'stroke="{color}"{style}/>')


def axes(x0, x1, y0, y1, xticks, yticks, fx, fy):
    """Frame of a plot: x0..x1 and y0 (bottom)..y1 (top) in pixels, with labelled ticks."""
    path(f"M{x0} {y1}V{y0}H{x1}")
    for v in xticks:
        path(f"M{fx(v):.1f} {y0}v4")
        text(fx(v), y0 + 17, f"{v:g}")
    for v in yticks:
        path(f"M{x0} {fy(v):.1f}h-4")
        text(x0 - 7, fy(v) + 4, f"{v:g}", "end")


def save():
    out.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")


C, A, B = 80, 150, 235  # rows of the three qubits
path(f"M52 {C}H258M72 {A}H258M72 {B}H392")
path(f"M72 {A}L52 {(A + B) / 2}L72 {B}", RED, 2)
rect(8, 48, 278, 128, BLUE, "none", "6 4")
rect(8, 208, 418, 54, GREEN, "none", "2 3")
text(16, 42, "Alice", "start", BLUE)
text(16, 280, "Bob", "start", GREEN)
text(46, C + 4, "|φ&gt;", "end")
text(46, (A + B) / 2 + 4, "|Φ⁺&gt;", "end", RED)
text(82, C - 7, "C")
text(82, A - 7, "A")
text(82, B - 7, "B")
dot(135, C, INK)                                   # controlled NOT, C controls A
out.append(f'<circle cx="135" cy="{A}" r="10" fill="white" stroke="{INK}"/>')
path(f"M135 {C}V{A + 10}M125 {A}h20")
rect(170, C - 14, 28, 28)
text(184, C + 4, "H")
for y in (C, A):                                   # meters
    rect(228, y - 14, 36, 28)
    path(f"M235 {y + 7}a11 11 0 0 1 22 0M246 {y + 7}l7 -13")
path(f"M264 {A - 1.5}H308.5V{B - 14}M264 {A + 1.5}H305.5V{B - 14}", INK)   # classical bits
path(f"M264 {C - 1.5}H363.5V{B - 14}M264 {C + 1.5}H360.5V{B - 14}", INK)
text(272, C - 8, "a", "start")
text(272, A - 8, "b", "start")
for x, name, bit in ((307, "X", "b"), (362, "Z", "a")):
    rect(x - 15, B - 14, 30, 28)
    text(x, B + 4, f'{name}<tspan dy="-5" font-size="9">{bit}</tspan>')
text(396, B + 4, "|φ&gt;", "start")
text(350, 62, "two classical bits")
text(200, 302, "time runs from left to right")


def fx(w):
    return 482 + w * 180


def fy(f):
    return 262 - (f - 0.4) / 0.65 * 226


axes(482, 662, 262, 36, (0, 0.5, 1), (0.4, 0.6, 0.8, 1), fx, fy)
curve([(fx(0), fy(0.5)), (fx(1), fy(1))], BLUE)
path(f"M{fx(0)} {fy(2 / 3):.1f}H{fx(1)}", RED, 1.5, "6 4")
path(f"M{fx(1 / 3):.1f} {fy(2 / 3):.1f}V262", INK, 1, "1 4")
dot(fx(1 / 3), fy(2 / 3), INK)
text(fx(1), fy(2 / 3) + 16, "no entanglement", "end", RED)
text(fx(1), fy(2 / 3) + 31, "2/3", "end", RED)
text(fx(0.56), fy(0.86), "(1 + w)/2", "end", BLUE)
text(fx(1 / 3) + 5, 252, "w = 1/3", "start")
text(fx(0.5), 300, "Bell-state fraction w")
vtext(444, 149, "average fidelity")
save()
