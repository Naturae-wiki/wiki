"""Hall effect: sign of the Hall voltage for the two kinds of carrier, and the two-carrier coefficient.

Left: bars carrying the same current to the right in a field towards the reader. The magnetic force pushes
both kinds of carrier to the lower edge, so the voltage has opposite signs.
Right: R_H for n electrons and p = n/2 holes twice as mobile, in units of 1/(ne), against b = mu_e B:
    R_H = [p mh^2 - n me^2 + (p - n) me^2 mh^2 B^2] / {e [(p mh + n me)^2 + (p - n)^2 me^2 mh^2 B^2]}.
Used by content/condensed-matter-physics/electrons-in-solids/hall-effect.md.

Run: python figures/condensed-matter-physics/electrons-in-solids/hall-geometry-and-two-carriers.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 720, 330
X0, X1, Y0, Y1 = 440, 700, 262, 40
P, M = 0.5, 2.0            # p/n and mu_h/mu_e


def rh(b):
    return (P * M**2 - 1 + (P - 1) * M**2 * b * b) / ((P * M + 1) ** 2 + (P - 1) ** 2 * M**2 * b * b)


def px(b):
    return X0 + b / 6 * (X1 - X0)


def py(r):
    return Y0 - (r + 2.3) / 2.9 * (Y0 - Y1)


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def arrow(x0, y0, x1, y1, color, w=1.8):
    """Straight horizontal or vertical arrow."""
    s = 1 if (x1 + y1) > (x0 + y0) else -1
    if y0 == y1:
        head = f"M{x1 - 7 * s} {y1 - 4}L{x1} {y1}L{x1 - 7 * s} {y1 + 4}"
    else:
        head = f"M{x1 - 4} {y1 - 7 * s}L{x1} {y1}L{x1 + 4} {y1 - 7 * s}"
    return f'<path d="M{x0} {y0}L{x1} {y1}{head}" fill="none" stroke="{color}" stroke-width="{w}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
BX, BW, BH = 70, 230, 84
for top, name, color, sgn, up, low in ((40, "electrons", BLUE, -1, "+", "−"), (190, "holes", RED, 1, "−", "+")):
    out.append(f'<rect x="{BX}" y="{top}" width="{BW}" height="{BH}" fill="{color}" fill-opacity="0.08" stroke="{INK}"/>')
    out += [text(BX + 18 + 32 * i, top - 4, up, extra=' font-size="14"') for i in range(7)]
    out += [text(BX + 18 + 32 * i, top + BH + 14, low, extra=' font-size="14"') for i in range(7)]
    out.append(arrow(8, top + BH // 2, 62, top + BH // 2, INK, 2.4))
    out.append(text(34, top + BH / 2 - 9, 'current', extra=' font-size="11"'))
    cx, cy = BX + 120, top + 32
    out.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="white" stroke="{color}" stroke-width="2"/>')
    out.append(text(cx, cy + 4.5, "−" if sgn < 0 else "+", color, extra=' font-size="14"'))
    out.append(arrow(cx + 11 * sgn, cy, cx + 58 * sgn, cy, color))
    out.append(text(cx + 36 * sgn, cy - 8, "velocity", color, extra=' font-size="11"'))
    out.append(arrow(cx, cy + 11, cx, cy + 44, color))
    out.append(text(cx + 6 * -sgn, cy + 36, "magnetic force", color, "start" if sgn < 0 else "end", ' font-size="11"'))
    ex = BX + BW + 18
    a, b = (top + 6, top + BH - 6) if sgn < 0 else (top + BH - 6, top + 6)
    out.append(arrow(ex, a, ex, b, INK))
    out.append(text(ex + 8, top + BH / 2 - 3, "Hall", anchor="start"))
    out.append(text(ex + 8, top + BH / 2 + 12, "field", anchor="start"))
    out.append(text(BX + (BW - 6 if sgn < 0 else 6), top + 14, name, color, "end" if sgn < 0 else "start", ' font-weight="bold"'))
    fx = BX + 24 if sgn < 0 else BX + BW - 24
    fy = top + BH - 16
    out.append(f'<circle cx="{fx}" cy="{fy}" r="6" fill="white" stroke="{INK}"/><circle cx="{fx}" cy="{fy}" r="1.8"/>')
    out.append(text(fx, fy - 9, "B"))
out.append(text(BX + BW / 2, 318, 'B points towards the reader in both bars'))

ticks = "".join(f"M{px(b):.1f} {Y0}v4" for b in range(0, 7)) + "".join(f"M{X0} {py(r):.1f}h-4" for r in (-2, -1, 0))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {py(0):.1f}H{X1}" stroke="{INK}" stroke-width="0.7"/>')
out.append(f'<path d="M{X0} {py(-2):.1f}H{X1}" stroke="{BLUE}" stroke-width="1.4" stroke-dasharray="6 4"/>')
out.append(f'<path d="M{X0} {py(.25):.1f}H{px(3.2):.1f}" stroke="{RED}" stroke-width="1.4" stroke-dasharray="2 3"/>')
pts = "L".join(f"{px(i / 20):.1f} {py(rh(i / 20)):.1f}" for i in range(121))
out.append(f'<path d="M{pts}" fill="none" stroke="{INK}" stroke-width="2.2"/>')
out += [text(px(b), Y0 + 17, b) for b in range(7)]
out += [text(X0 - 8, py(r) + 4, str(r).replace("-", "−"), anchor="end") for r in (-2, -1, 0)]
out.append(text((X0 + X1) / 2, Y0 + 38, 'magnetic field, μₑB'))
out.append(f'<text transform="translate(404 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">Hall coefficient × ne</text>')
out += [text((X0 + X1) / 2, 18, "electrons and fewer, faster holes"),
        text(px(3.3), py(.25) + 4, "weak-field value", RED, "start"),
        text(px(1.2), py(-2) + 15, "strong-field limit", BLUE, "start"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
