"""Millikan's experiment: forces on the drop, and the equal steps in its speed.

Left: a negative drop between the plates, falling with the field off (drag up balances the
weight less buoyancy) and rising with the field on (electric force up balances weight and drag).
Arrow lengths are to scale for a drop of radius 0.69 micrometres carrying 3 elementary charges
at 500 V across 6.0 mm; drag is proportional to the speeds 0.056 and 0.133 mm/s. Right: the sum
of falling and rising speeds measured for the same drop with four different charges (data of the
page), against the number n of charges, with the line n * step fitted through the origin.
Used by content/experimental-methods/modern-physics-laboratory/millikan-oil-drop-experiment.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/modern-physics-laboratory/oil-drop-forces-and-steps.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 350
DIST = 1.0                              # mm
T_FALL, T_RISE = 18.0, (7.42, 5.10, 3.83, 2.60)     # s
N = (3, 4, 5, 7)
vf = DIST / T_FALL
sums = [vf + DIST / t for t in T_RISE]
step = sum(n * s for n, s in zip(N, sums)) / sum(n * n for n in N)
X0, X1, TOP, BOT = 420, 655, 40, 285


def text(x, y, s, anchor="middle", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def varrow(x, y, length, color, dash=""):
    """Vertical arrow from (x, y); positive length points up."""
    s = 1 if length > 0 else -1
    tip = y - length
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x:.1f} {y:.1f}V{tip + 8 * s:.1f}" stroke="{color}" stroke-width="3"{style}/>'
            f'<polygon points="{x:.1f},{tip:.1f} {x - 5:.1f},{tip + 10 * s:.1f} '
            f'{x + 5:.1f},{tip + 10 * s:.1f}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- Left: the two force balances ---
K = 28 / vf                             # pixels per (mm/s): force = b * speed
weight, up = K * vf, K * 3 * step       # electric force = b * (fall + rise speed)
drag_rise = up - weight
Y = 170
for c, title in ((95, "Field off: falls"), (260, "Field on: rises")):
    out.append(f'<path d="M{c - 65} 45H{c + 65}M{c - 65} 295H{c + 65}" stroke="{INK}" '
               f'stroke-width="5"/>' + text(c, 20, title))
out.append(text(260, 36, "+ + + + + +") + text(260, 316, "− − − − − −"))
out.append(varrow(95, Y - 9, weight, GREEN, "5 3") + varrow(95, Y + 9, -weight, INK))
out.append(text(106, Y - 24, "drag", "start", GREEN) + text(106, Y + 32, "weight", "start"))
out.append(varrow(260, Y - 9, up, RED))
out.append(varrow(252, Y + 9, -weight, INK) + varrow(268, Y + 9, -drag_rise, GREEN, "5 3"))
out.append(text(271, Y - 60, "electric", "start", RED))
out.append(text(244, Y + 32, "weight", "end") + text(279, Y + 50, "drag", "start", GREEN))
for c in (95, 260):
    out.append(f'<circle cx="{c}" cy="{Y}" r="10" fill="#ffffff" stroke="{INK}" stroke-width="2"/>'
               f'<path d="M{c - 5} {Y}h10" stroke="{INK}" stroke-width="2"/>')
out.append(varrow(48, Y - 20, -40, BLUE) + text(48, Y + 40, "motion", color=BLUE))
out.append(varrow(212, Y + 5, 40, BLUE) + text(212, Y - 45, "motion", color=BLUE))


# --- Right: speed sum against the number of charges ---
def px(n):
    return X0 + n / 8 * (X1 - X0)


def py(s):
    return BOT - s / 0.5 * (BOT - TOP)


out.append(f'<path d="M{X0} {TOP}V{BOT}H{X1}" fill="none" stroke="{INK}"/>')
for n in range(1, 8):
    out.append(f'<path d="M{X0} {py(n * step):.1f}H{px(n):.1f}V{BOT}" fill="none" stroke="{INK}" '
               f'stroke-dasharray="2 4" opacity="0.6"/>')
out.append(f'<path d="M{px(0):.1f} {py(0):.1f}L{px(7.7):.1f} {py(7.7 * step):.1f}" stroke="{BLUE}" '
           f'stroke-width="1.8"/>')
for n, s in zip(N, sums):
    out.append(f'<circle cx="{px(n):.1f}" cy="{py(s):.1f}" r="5" fill="{RED}"/>')
for n in range(9):
    out.append(f'<path d="M{px(n):.1f} {BOT}v4" stroke="{INK}"/>' + text(px(n), BOT + 19, n))
for i in range(6):
    out.append(f'<path d="M{X0} {py(i / 10):.1f}h-4" stroke="{INK}"/>'
               + text(X0 - 8, py(i / 10) + 5, f"{i / 10:.1f}", "end"))
out.append(text((X0 + X1) / 2, 20, "One drop, four different charges"))
out.append(text((X0 + X1) / 2, BOT + 42, "number of elementary charges n"))
out.append(f'<text transform="translate(378 {(TOP + BOT) / 2}) rotate(-90)" text-anchor="middle">'
           'fall + rise speed (mm/s)</text>')
out.append(f'<rect x="{X0 + 8}" y="51" width="128" height="20" fill="#ffffff" fill-opacity="0.9"/>')
out.append(text(X0 + 12, 66, f"step {step:.3f} mm/s", "start", BLUE))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
