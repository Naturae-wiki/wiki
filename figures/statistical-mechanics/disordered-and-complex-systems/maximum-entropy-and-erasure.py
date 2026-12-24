"""Left: maximum-entropy probabilities of the faces of a die with mean 3.5 and with mean 4.5.
Right: smallest mean heat needed to reset a bit that is 0 with probability p, k_B T times the
entropy of the bit in nats.
Used by content/statistical-mechanics/disordered-and-complex-systems/information-and-statistical-mechanics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/disordered-and-complex-systems/maximum-entropy-and-erasure.py
"""
from math import exp, log
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H, YB, YT = 690, 300, 244, 34


def die(lam):
    w = [exp(-lam * k) for k in range(1, 7)]
    return [x / sum(w) for x in w]


def solve(mean):
    """Multiplier lambda that gives the requested mean, by bisection."""
    lo, hi = -5.0, 5.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if sum(k * p for k, p in zip(range(1, 7), die(mid))) > mean:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" {extra}>{s}</text>')


# --- Left: the die ---
def py(p):
    return YB - p / 0.4 * (YB - YT)


out.append(f'<path d="M56 {YT}V{YB}H326' + "".join(f"M56 {py(i / 10):.1f}h-4" for i in range(5))
           + f'" fill="none" stroke="{INK}"/>')
for i in range(5):
    text(48, py(i / 10) + 4, f"{i / 10:g}", 'text-anchor="end"')
for k, p in enumerate(die(solve(4.5))):
    x = 68 + 43 * k
    out.append(f'<rect x="{x}" y="{py(p):.1f}" width="30" height="{YB - py(p):.1f}" fill="{BLUE}" '
               f'fill-opacity="0.35" stroke="{BLUE}"/>')
    text(x + 15, py(p) - 5, f"{p:.3f}", f'text-anchor="middle" font-size="11" fill="{BLUE}"')
    text(x + 15, YB + 17, k + 1, 'text-anchor="middle"')
y = py(1 / 6)
out.append(f'<path d="M56 {y:.1f}H326" stroke="{RED}" stroke-width="2" stroke-dasharray="6 4"/>')
text(191, YB + 38, "face of the die", 'text-anchor="middle"')
text(0, 0, "probability", f'transform="translate(16 {(YB + YT) / 2:.0f}) rotate(-90)" text-anchor="middle"')
text(66, 58, "bars: mean 4.5", f'fill="{BLUE}"')
text(66, 76, "dashed: mean 3.5", f'fill="{RED}"')

# --- Right: heat of erasure ---
X0, X1 = 420, 670


def qx(p):
    return X0 + p * (X1 - X0)


def qy(q):
    return YB - q / 0.8 * (YB - YT)


def nats(p):
    return 0.0 if p in (0, 1) else -p * log(p) - (1 - p) * log(1 - p)


out.append(f'<path d="M{X0} {YT}V{YB}H{X1}' + "".join(f"M{X0} {qy(i / 5):.1f}h-4M{qx(i / 4):.1f} {YB}v4"
                                                     for i in range(5)) + f'" fill="none" stroke="{INK}"/>')
for i in range(5):
    text(X0 - 8, qy(i / 5) + 4, f"{i / 5:g}", 'text-anchor="end"')
    text(qx(i / 4), YB + 17, f"{i / 4:g}", 'text-anchor="middle"')
pts = " ".join(f"{qx(i / 100):.1f},{qy(nats(i / 100)):.1f}" for i in range(101))
out.append(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="2"/>')
for p, color, s, dx, dy, anchor in ((0.5, RED, "ln 2 = 0.693", 0, -10, "middle"),
                                    (0.9, BLUE, "0.325", 8, -4, "start")):
    out.append(f'<circle cx="{qx(p):.1f}" cy="{qy(nats(p)):.1f}" r="5" fill="{color}"/>')
    text(qx(p) + dx, qy(nats(p)) + dy, s, f'text-anchor="{anchor}" fill="{color}"')
text((X0 + X1) / 2, qy(0.3), "forbidden on average", 'text-anchor="middle"')
text((X0 + X1) / 2, YB + 38, "probability that the bit is 0", 'text-anchor="middle"')
text(0, 0, "least mean heat / (k T)", f'transform="translate(376 {(YB + YT) / 2:.0f}) rotate(-90)" text-anchor="middle"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
