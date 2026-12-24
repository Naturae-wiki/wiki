"""Alveolar gas pressures and blood oxygen content against the ventilation-perfusion ratio.

Each alveolar unit is in steady state with venous blood at PO2 40 and PCO2 45 mmHg, room air at
760 mmHg. Its PO2 and PCO2 solve: O2 uptake per litre of blood = C(PO2) - C(40), CO2 released per
litre = K(45, 40) - K(PCO2, PO2) = r PCO2 / 0.863, and the alveolar gas equation with the unit's
own R. C = 1.39 * 150 S + 0.0314 P with S = P^2.7 / (P^2.7 + 27^2.7); K is an assumed fit to the
carbon dioxide curve, 480 (P/40)^0.4 + 62 (0.97 - S) mL/L.
Used by content/physiology/respiratory-physiology/ventilation-perfusion-matching.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/physiology/respiratory-physiology/ventilation-perfusion-ratio.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H, TOP, BOT = 680, 370, 50, 300
F, PI = 0.21, 0.21 * (760 - 47)


def bisect(f, a, b):
    """Root of a function that falls from positive to negative on [a, b]."""
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if f(m) > 0 else (a, m)
    return a


def sat(p):
    return p ** 2.7 / (p ** 2.7 + 27 ** 2.7)


def o2(p):
    return 208.5 * sat(p) + 0.0314 * p


def co2(pc, po):
    return 480 * (pc / 40) ** 0.4 + 62 * (0.97 - sat(po))


def unit(r):
    def po(pc):
        return bisect(lambda p: PI - pc * F - (1 - F) * (o2(p) - o2(40)) * 0.863 / r - p, 40, PI)
    pc = bisect(lambda c: co2(45, 40) - co2(c, po(c)) - r * c / 0.863, 0.001, 45)
    return po(pc), pc


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def axes(x0, x1, ylo, yhi, yt, yl):
    px = lambda r: round(x0 + (log10(r) + 2) / 4 * (x1 - x0))
    py = lambda v: round(BOT - (v - ylo) / (yhi - ylo) * (BOT - TOP))
    xt = (0.01, 0.1, 1, 10, 100)
    out.append(f'<path d="M{x0} {TOP}V{BOT}H{x1}' + "".join(f"M{px(v)} {BOT}v4" for v in xt)
               + "".join(f"M{x0} {py(v)}h-4" for v in yt) + f'" fill="none" stroke="{INK}"/>')
    for v in xt:
        text(px(v), BOT + 18, v)
    for v in yt:
        text(x0 - 8, py(v) + 4, v, "end")
    text((x0 + x1) // 2, BOT + 38, "ventilation-perfusion ratio")
    text(x0, BOT + 56, "towards shunt", "start", ' font-size="11"')
    text(x1, BOT + 56, "towards dead space", "end", ' font-size="11"')
    out.append(f'<text transform="translate({x0 - 40} {(TOP + BOT) // 2}) rotate(-90)" text-anchor="middle">{yl}</text>')
    return px, py


def line(pts, col, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append('<polyline points="' + " ".join(f"{x},{y}" for x, y in pts)
               + f'" fill="none" stroke="{col}" stroke-width="2.5"{d}/>')


R = [10 ** (-2 + i / 12) for i in range(49)]
U = [unit(r) for r in R]
px, py = axes(55, 325, 0, 160, range(0, 161, 40), "alveolar pressure / mmHg")
line([(px(r), py(u[0])) for r, u in zip(R, U)], RED)
line([(px(r), py(u[1])) for r, u in zip(R, U)], BLUE, "7 4")
out.append(f'<path d="M{px(.85)} {BOT}V{TOP}" stroke="{INK}" stroke-dasharray="2 4"/>')
text(190, 22, "gas in the alveoli", extra=' font-weight="bold"')
text(px(.85) - 6, 62, "ideal, 0.85", "end", ' font-size="11"')
text(px(3) + 4, py(118), "oxygen", "start", f' fill="{RED}"')
text(px(3) + 14, py(38), "carbon dioxide", "start", f' fill="{BLUE}"')

qx, qy = axes(405, 660, 150, 220, range(150, 221, 10), "oxygen in the blood leaving / (mL/L)")
line([(qx(r), qy(o2(u[0]))) for r, u in zip(R, U)], RED)
text(537, 22, "oxygen the blood carries away", extra=' font-weight="bold"')
a, b = (o2(unit(r)[0]) for r in (0.2, 1.5))
m = (a + b) / 2
print("contents", round(a, 1), round(b, 1), "mixed", round(m, 1), "at 0.85", round(o2(unit(.85)[0]), 1))
out.append(f'<path d="M{qx(.2)} {qy(a)}L{qx(1.5)} {qy(b)}" stroke="{INK}" stroke-dasharray="2 3"/>')
out.append(f'<path d="M405 {qy(m)}H{(qx(.2) + qx(1.5)) // 2}" stroke="{OCHRE}" stroke-dasharray="7 4" stroke-width="2"/>')
for x, v, c in ((qx(.2), a, RED), (qx(1.5), b, RED), ((qx(.2) + qx(1.5)) // 2, m, OCHRE)):
    out.append(f'<circle cx="{x}" cy="{qy(v)}" r="4.5" fill="{c}"/>')
text(qx(.2) + 10, qy(a) + 12, "A, ratio 0.2", "start")
text(qx(1.5), qy(b) - 12, "B, ratio 1.5")
text(412, qy(m) - 7, "mixed", "start", f' fill="{OCHRE}"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
