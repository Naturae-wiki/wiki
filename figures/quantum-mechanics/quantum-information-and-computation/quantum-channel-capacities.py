"""Capacities of four standard qubit channels against the noise parameter.

Left: classical capacity, in bits per use. Right: quantum capacity, in qubits per use; for the
depolarizing channel the hashing rate, a lower bound, is drawn because the capacity is unknown.
Used by content/quantum-mechanics/quantum-information-and-computation/quantum-channels.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/quantum-information-and-computation/quantum-channel-capacities.py
"""
from math import log2, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H, Y0, Y1 = 690, 318, 262, 38
PMAX = 0.6


def h(x):
    """Binary entropy in bits."""
    return 0.0 if x <= 0 or x >= 1 else -x * log2(x) - (1 - x) * log2(1 - x)


def best(f, n=1000):
    """Largest value of f on a grid of [0, 1]."""
    return max(f(i / n) for i in range(n + 1))


def c_damping(g):
    return best(lambda s: h((1 - g) * s) - h((1 + sqrt(1 - 4 * g * (1 - g) * s * s)) / 2))


def q_damping(g):
    return 0.0 if g >= 0.5 else best(lambda s: h((1 - g) * s) - h(g * s))


CLASSICAL = [
    (GREEN, "", "phase flip", lambda p: 1.0),
    (INK, "9 4", "erasure", lambda p: 1 - p),
    (BLUE, "", "amplitude damping", c_damping),
    (RED, "3 3", "depolarizing", lambda p: 1 - h(2 * p / 3)),
]
QUANTUM = [
    (GREEN, "", "phase flip", lambda p: 1 - h(p)),
    (INK, "9 4", "erasure", lambda p: max(0.0, 1 - 2 * p)),
    (BLUE, "", "amplitude damping", q_damping),
    (RED, "3 3", "depolarizing*", lambda p: max(0.0, 1 - h(p) - p * log2(3))),
]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for x0, title, curves in ((52, "classical capacity, bits per use", CLASSICAL),
                          (396, "quantum capacity, qubits per use", QUANTUM)):
    def px(p):
        return x0 + p / PMAX * 280

    def py(c):
        return Y0 - c * (Y0 - Y1)

    out.append(f'<text x="{x0 - 20}" y="16" font-weight="bold">{title}</text>')
    ticks = "".join(f"M{px(i / 10):.1f} {Y0}v4" for i in range(7))
    ticks += "".join(f"M{x0} {py(i / 4):.1f}h-4" for i in range(5))
    out.append(f'<path d="M{x0} {Y1}V{Y0}H{px(PMAX):.1f}{ticks}" fill="none" stroke="{INK}"/>')
    for i in range(7):
        out.append(f'<text x="{px(i / 10):.1f}" y="{Y0 + 17}" text-anchor="middle">{i / 10:g}</text>')
    for i in range(5):
        out.append(f'<text x="{x0 - 7}" y="{py(i / 4) + 4:.1f}" text-anchor="end">{i / 4:g}</text>')
    out.append(f'<text x="{px(0.3):.1f}" y="{Y0 + 38}" text-anchor="middle">noise probability '
               f'(p, γ or q)</text>')
    for i, (color, dash, name, f) in enumerate(curves):
        ly = 0.97 - 0.085 * i
        pts = " ".join(f"{px(p):.1f},{py(f(p)):.1f}" for p in (i / 100 for i in range(61)))
        style = f' stroke-dasharray="{dash}"' if dash else ""
        width = 3.2 if color == GREEN else 2
        out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{style}/>')
        if curves is QUANTUM:
            y = py(ly)
            out.append(f'<path d="M{px(0.29):.1f} {y - 4:.1f}h28" stroke="{color}" '
                       f'stroke-width="{width}"{style}/>')
            out.append(f'<text x="{px(0.29) + 33:.1f}" y="{y:.1f}" fill="{color}">{name}</text>')
out.append(f'<text x="{396 + 0.29 / PMAX * 280:.1f}" y="{Y0 - 0.63 * (Y0 - Y1):.1f}" font-size="11">'
           f'* only a lower bound for</text>')
out.append(f'<text x="{396 + 0.29 / PMAX * 280:.1f}" y="{Y0 - 0.565 * (Y0 - Y1):.1f}" font-size="11">'
           f'the quantum capacity</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
