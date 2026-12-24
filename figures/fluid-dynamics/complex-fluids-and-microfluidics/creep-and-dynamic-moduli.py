"""The two simplest models of viscoelasticity.

Left: strain under a constant stress applied at t = 0 and removed at t = 3 (in units of
lambda = eta/G, strain in units of tau0/G) for the Maxwell model (spring and dashpot in series)
and the Kelvin-Voigt model (in parallel). Right: storage and loss moduli of the Maxwell model,
G'/G = x^2/(1 + x^2) and G''/G = x/(1 + x^2) with x = omega * lambda, on logarithmic axes.
Used by content/fluid-dynamics/complex-fluids-and-microfluidics/rheology.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import exp, log10
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 340


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" stroke="{color}" stroke-width="2.3"{d}/>'


def spring(x, y):
    """Horizontal spring of length 40."""
    return f"M{x} {y}h5l3 -6 6 12 6 -12 6 12 6 -12 3 6h5"


def dashpot(x, y):
    """Horizontal dashpot of length 40: piston in an open cylinder."""
    return f"M{x} {y}h20m0 -5v10M{x + 12} {y - 8}h16v16h-16M{x + 28} {y}h12"


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="none">']

# --- Left: model sketches, then creep and recovery ---
out.append(f'<path d="{spring(62, 50)}{dashpot(102, 50)}" stroke="{RED}" stroke-width="1.6"/>')
out.append(f'<path d="M208 50h10M218 36v28{spring(218, 36)}{dashpot(218, 64)}M258 36v28M258 50h10" '
           f'stroke="{BLUE}" stroke-width="1.6"/>')
out.append(text(102, 18, "Maxwell", RED) + text(238, 18, "Kelvin-Voigt", BLUE))
X0, Y0, SX, SY, T1 = 44, 290, 44, 45, 3
out.append(f'<path d="M{X0} 92V{Y0}h{6 * SX}" stroke="{INK}"/>')
out.append(f'<path d="M{X0 + T1 * SX} 100V{Y0}" stroke="{INK}" stroke-width=".8" stroke-dasharray="2 3"/>')
kv1 = 1 - exp(-T1)
ts = [i / 10 for i in range(61)]
out.append(line([(X0, Y0), (X0, Y0 - SY), (X0 + T1 * SX, Y0 - SY * (1 + T1)),
                 (X0 + T1 * SX, Y0 - SY * T1), (X0 + 6 * SX, Y0 - SY * T1)], RED))
out.append(line([(X0 + SX * t, Y0 - SY * (1 - exp(-t) if t <= T1 else kv1 * exp(T1 - t)))
                 for t in ts], BLUE, "8 4"))
out.append(text(X0 + 10, 112, "stress on", INK, "start"))
out.append(text(X0 + T1 * SX + 10, 112, "stress off", INK, "start"))
for t in (0, 3, 6):
    out.append(text(X0 + t * SX, Y0 + 18, t))
out.append(text(X0 + 3 * SX, Y0 + 40, "time, in units of λ"))
out.append(text(0, 0, "strain", INK, "middle", f' transform="translate(28 {(Y0 + 92) / 2:.0f}) rotate(-90)"'))

# --- Right: moduli ---
A0, B0, DX, DY = 400, 290, 58, 72             # pixels per factor of ten
out.append(text(A0 + 2 * DX, 18, "Maxwell model, oscillating strain"))
out.append(f'<path d="M{A0} 50V{B0}h{4 * DX}" stroke="{INK}"/>')


def mod(fun):
    pts = [(-2 + i / 12, log10(fun(10 ** (-2 + i / 12)))) for i in range(49)]
    return [(A0 + (a + 2) * DX, B0 - (b + 3) * DY) for a, b in pts if b >= -3]


out.append(line(mod(lambda x: x * x / (1 + x * x)), RED))
out.append(line(mod(lambda x: x / (1 + x * x)), BLUE, "8 4"))
out.append(f'<path d="M{A0 + 2 * DX} 62V{B0}" stroke="{INK}" stroke-width=".8" stroke-dasharray="2 3"/>')
for e, name in enumerate(("0.01", "0.1", "1", "10", "100")):
    out.append(f'<path d="M{A0 + e * DX} {B0}v5" stroke="{INK}"/>' + text(A0 + e * DX, B0 + 18, name))
for e, name in enumerate(("0.001", "0.01", "0.1", "1")):
    out.append(f'<path d="M{A0} {B0 - e * DY}h-5" stroke="{INK}"/>'
               + text(A0 - 9, B0 - e * DY + 5, name, INK, "end"))
out.append(text(A0 + 2 * DX, B0 + 40, "ω λ"))
out.append(text(A0 + 2.9 * DX, 65, "G′ (elastic)", RED, "start"))
out.append(text(A0 + 3.02 * DX, 130, "G″ (viscous)", BLUE, "start"))
out.append(text(A0 + 14, 46, "modulus / G", INK, "start"))
out.append(text(A0 + 22, 90, "flows", INK, "start") + text(A0 + 2 * DX + 28, 268, "springs back", INK, "start"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
