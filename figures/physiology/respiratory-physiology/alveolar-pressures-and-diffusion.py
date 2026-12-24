"""Alveolar pressures against ventilation, and oxygen uptake along a pulmonary capillary.

Left: PACO2 = 863 VCO2 / VA with VCO2 = 200 mL/min, and PAO2 from the full alveolar gas equation
with PB = 760 mmHg, FIO2 = 0.21 and R = 0.8. Right: Pc(t) from Vc dC/dt = D (PA - Pc), where
C = 1.39 Hb S + 0.0314 P (mL/L), Hb = 150 g/L, S = P^2.7 / (P^2.7 + 27^2.7), Vc = 75 mL and a
flow of 5 L/min, so that the transit takes 0.9 s. D = 25 and 6 mL/(min mmHg) at PA = 100 mmHg,
and D = 25 at PA = 50 mmHg with mixed venous blood at 32 mmHg. D and Vc are assumed round values.
Used by content/physiology/respiratory-physiology/alveolar-gas-exchange.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/physiology/respiratory-physiology/alveolar-pressures-and-diffusion.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H, TOP, BOT = 680, 350, 50, 290
PI, F, R = 0.21 * (760 - 47), 0.21, 0.8
VC, FLOW = 0.075, 5 / 60                          # L, L/s
TRANSIT = VC / FLOW                               # s
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')



def axes(x0, x1, xmax, xt, ymax, yt, xl):
    px = lambda v: round(x0 + v / xmax * (x1 - x0))
    py = lambda v: round(BOT - v / ymax * (BOT - TOP))
    out.append(f'<path d="M{x0} {TOP}V{BOT}H{x1}' + "".join(f"M{px(v)} {BOT}v4" for v in xt)
               + "".join(f"M{x0} {py(v)}h-4" for v in yt) + f'" fill="none" stroke="{INK}"/>')
    for v in xt:
        text(px(v), BOT + 18, v)
    for v in yt:
        text(x0 - 8, py(v) + 4, v, "end")
    text((x0 + x1) // 2, BOT + 40, xl)
    return px, py


def line(pts, col, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append('<polyline points="' + " ".join(f"{x},{y}" for x, y in pts)
               + f'" fill="none" stroke="{col}" stroke-width="2.5"{d}/>')


def pco2(va):
    return 863 * 0.2 / va


def po2(va):
    return PI - pco2(va) * (F + (1 - F) / R)


px, py = axes(55, 320, 12, range(0, 13, 2), 150, range(0, 151, 25), "alveolar ventilation / (L/min)")
va = [1.5 + 0.25 * i for i in range(43)]
line([(px(v), py(po2(v))) for v in va if po2(v) > 0], RED)
line([(px(v), py(pco2(v))) for v in va], BLUE, "7 4")
out.append(f'<path d="M{px(4.2)} {BOT}V{TOP}" stroke="{INK}" stroke-dasharray="2 4"/>')
for v, c in ((po2(4.2), RED), (pco2(4.2), BLUE)):
    out.append(f'<circle cx="{px(4.2)}" cy="{py(v)}" r="4" fill="{c}"/>')
text(188, 22, "ventilation sets the pressures", extra=' font-weight="bold"')
text(px(4.2) + 6, 66, "rest, 4.2", "start", ' font-size="11"')
text(315, py(po2(9)) + 30, "oxygen", "end", f' fill="{RED}"')
text(315, py(pco2(9)) - 14, "carbon dioxide", "end", f' fill="{BLUE}"')
out.append(f'<text transform="translate(14 {(TOP + BOT) // 2}) rotate(-90)" text-anchor="middle">'
           'alveolar pressure / mmHg</text>')


def content(p):
    return 1.39 * 150 * p ** 2.7 / (p ** 2.7 + 27 ** 2.7) + 0.0314 * p


def inverse(c):
    a, b = 0.0, 200.0
    for _ in range(40):
        m = (a + b) / 2
        a, b = (m, b) if content(m) < c else (a, m)
    return a


def uptake(d, pa, pv, n=1800):
    c, p, r = content(pv), pv, [pv]
    for _ in range(n):
        c += d / 60 * (pa - p) / VC * TRANSIT / n
        p = inverse(c)
        r.append(p)
    return r


qx, qy = axes(405, 660, 0.9, [0, 0.3, 0.6, 0.9], 120, range(0, 121, 20), "time in the capillary / s")
text(532, 22, "oxygen in capillary blood", extra=' font-weight="bold"')
for d, pa, pv, col, dash in ((25, 100, 40, RED, ""), (6, 100, 40, OCHRE, "7 4"), (25, 50, 32, BLUE, "2 4")):
    r = uptake(d, pa, pv)
    line([(qx(TRANSIT * i / 1800), qy(r[i])) for i in range(0, 1801, 60)], col, dash)
    print(d, pa, "end", round(r[-1], 1), "within 1 mmHg at",
          next((round(TRANSIT * i / 1800, 2) for i, p in enumerate(r) if pa - p < 1), None))
for v in (100, 50):
    out.append(f'<path d="M405 {qy(v)}H660" stroke="{INK}" stroke-width=".7" stroke-dasharray="1 3"/>')
text(500, qy(104), "normal wall", "start", f' fill="{RED}"')
text(655, qy(54), "diffusion slowed", "end", f' fill="{OCHRE}"')
text(655, qy(32), "thin air, 50 mmHg", "end", f' fill="{BLUE}"')
out.append(f'<text transform="translate(366 {(TOP + BOT) // 2}) rotate(-90)" text-anchor="middle">'
           'oxygen pressure / mmHg</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
