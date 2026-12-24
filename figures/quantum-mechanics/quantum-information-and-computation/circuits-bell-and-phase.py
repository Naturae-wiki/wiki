"""Two small quantum circuits and the output probabilities of the second.

Top left: Hadamard and controlled NOT prepare a Bell pair. Bottom left: a phase gate P(phi),
controlled by the upper qubit, acts on |1> and its phase is read on the upper qubit.
Right: probabilities cos^2(phi/2) and sin^2(phi/2) of the results 0 and 1.
Used by content/quantum-mechanics/quantum-information-and-computation/quantum-circuits.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/quantum-information-and-computation/circuits-bell-and-phase.py
"""
from math import cos, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def rect(x, y, w, h, color=INK, fill="white"):
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
               f'stroke="{color}"/>')


def dot(x, y, color=INK, r=4.5, fill=None):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>')


def gate(x, y, s, w=28):
    """Box with the name of a gate, centred on the wire."""
    rect(x - w / 2, y - 14, w, 28)
    text(x, y + 4, s)


def meter(x, y):
    """Measurement in the computational basis."""
    rect(x - 18, y - 14, 36, 28)
    path(f"M{x - 11} {y + 7}a11 11 0 0 1 22 0M{x} {y + 7}l7 -13")


def sub(s):
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3"> </tspan>'


# --- Circuit 1: Bell pair ---
text(14, 20, "Bell pair", "start", BLUE)
A, B = 54, 104
path(f"M52 {A}H320M52 {B}H320M196 {A}V{B + 10}")
for y in (A, B):
    text(46, y + 4, "|0&gt;", "end")
gate(110, A, "H")
dot(196, A)
dot(196, B, r=10, fill="white")
path(f"M186 {B}h20M196 {B - 10}v20")
for y in (A, B):
    meter(290, y)
for x, k in ((74, 0), (152, 1), (240, 2)):          # places where the text gives the state
    path(f"M{x} 36V122", RED, 1, "3 3")
    text(x, 138, f"ψ{sub(k)}", color=RED)

# --- Circuit 2: phase readout ---
text(14, 184, "Reading a phase", "start", BLUE)
A, B = 218, 268
path(f"M52 {A}H320M52 {B}H320M180 {A}V{B - 14}")
text(46, A + 4, "|0&gt;", "end")
text(46, B + 4, "|1&gt;", "end")
gate(110, A, "H")
dot(180, A)
gate(180, B, "P(φ)", 42)
gate(240, A, "H")
meter(290, A)
text(326, B + 4, "|1&gt;", "start")
text(180, 314, "time runs from left to right")

# --- Probabilities ---
X0, X1, Y0, Y1 = 420, 660, 268, 40


def fx(phi):
    return X0 + phi / (2 * pi) * (X1 - X0)


def fy(p):
    return Y0 - p * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}H{X1}")
for i, s in enumerate(("0", "π/2", "π", "3π/2", "2π")):
    path(f"M{fx(i * pi / 2):.1f} {Y0}v4")
    text(fx(i * pi / 2), Y0 + 17, s)
for v in (0, 0.5, 1):
    path(f"M{X0} {fy(v):.1f}h-4")
    text(X0 - 7, fy(v) + 4, f"{v:g}", "end")
for sign, color, dash in ((1, BLUE, ""), (-1, RED, "7 4")):
    pts = [(i * pi / 24, (1 + sign * cos(i * pi / 24)) / 2) for i in range(49)]
    path("M" + "L".join(f"{fx(a):.1f} {fy(p):.1f}" for a, p in pts), color, 2, dash)
for phi, name, dx, dy in ((pi / 4, "T", 10, -4), (pi / 2, "S", 12, 4), (pi, "Z", 7, -36)):
    path(f"M{fx(phi):.1f} {fy((1 + cos(phi)) / 2):.1f}V{fy((1 - cos(phi)) / 2):.1f}", INK, 1, "1 4")
    dot(fx(phi), fy((1 + cos(phi)) / 2), BLUE)
    text(fx(phi) + dx, fy((1 + cos(phi)) / 2) + dy, name, "start")
text(fx(1.72 * pi), fy(0.96), "result 0", "end", BLUE)
text(fx(1.72 * pi), fy(0.04), "result 1", "end", RED)
text((X0 + X1) / 2, 308, "phase φ of the controlled gate")
out.append(f'<text transform="translate(382 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'probability</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
