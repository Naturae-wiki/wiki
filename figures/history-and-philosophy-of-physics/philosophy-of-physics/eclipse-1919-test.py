"""The 1919 eclipse test: three predictions and the measured deflections at the Sun's limb.

Predictions computed from GM_sun and R_sun; measurements as published in 1920 (probable errors
converted to standard deviations); the third result was published without a stated error.
Used by content/history-and-philosophy-of-physics/philosophy-of-physics/popper-and-falsifiability.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/history-and-philosophy-of-physics/philosophy-of-physics/eclipse-1919-test.py
"""
from math import pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 290
X0, X1, Y0 = 170, 660, 232
GM, C, R = 1.32712440018e20, 299792458, 6.957e8     # SI
NEWTON = 2 * GM / (C**2 * R) * 180 / pi * 3600      # arcseconds
PE = 0.6745                                         # probable error / standard deviation
DATA = [("Sobral, 4-inch lens", 1.98, 0.12 / PE, 92), ("Principe", 1.61, 0.30 / PE, 142),
        ("Sobral, astrographic", 0.93, None, 192)]


def px(v):
    return X0 + (v + 0.1) / 2.5 * (X1 - X0)


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<path d="M{X0} {Y0}H{X1}" stroke="{INK}"/>']
for v in (0, 0.5, 1, 1.5, 2):
    o.append(f'<path d="M{px(v):.1f} {Y0}v5" stroke="{INK}"/><text x="{px(v):.1f}" y="{Y0 + 19}" text-anchor="middle">{v:g}</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 42}" text-anchor="middle">deflection at the limb of the Sun (arcseconds)</text>')
for v, a, b, color, dash in ((0, "no deflection", "0", INK, "2 4"), (NEWTON, "Newtonian", f"{NEWTON:.2f}", BLUE, "8 4"),
                             (2 * NEWTON, "Einstein 1915", f"{2 * NEWTON:.2f}", RED, "")):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="M{px(v):.1f} 50V{Y0}" stroke="{color}" stroke-width="2"{d}/>'
             f'<text x="{px(v):.1f}" y="26" text-anchor="middle">{a}</text><text x="{px(v):.1f}" y="42" text-anchor="middle">{b}</text>')
for name, m, s, y in DATA:
    o.append(f'<text x="{X0 - 14}" y="{y + 4}" text-anchor="end">{name}</text>')
    x = px(m)
    if s:
        a, b = px(m - s), px(m + s)
        o.append(f'<path d="M{a:.1f} {y}H{b:.1f}M{a:.1f} {y - 6}v12M{b:.1f} {y - 6}v12" stroke="{INK}" stroke-width="1.8"/>'
                 f'<circle cx="{x:.1f}" cy="{y}" r="5"/>')
    else:
        o.append(f'<circle cx="{x:.1f}" cy="{y}" r="5" fill="white" stroke="{INK}" stroke-width="1.8"/>'
                 f'<text x="{x + 14:.1f}" y="{y + 4}">out of focus, set aside</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
