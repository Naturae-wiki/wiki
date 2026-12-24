"""Schematic hormone curves of a 28-day menstrual cycle.

Figure for physiology/endocrine-physiology/reproductive-hormones.
Shapes are drawn by hand from sums of Gaussian bumps, each curve scaled to its own
maximum; they are not measurements. The phase lengths for 28-day cycles (follicular
15.4 d, luteal 12.6 d) are means from Bull et al. 2019.
Run: python3 menstrual-cycle-hormones.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 440
X0, X1 = 130, 650
OV, LEN, BLEED = 15.4, 28.0, 4.0
PEAK = OV - 0.5


def x(d):
    return round(X0 + (X1 - X0) * d / LEN)


def g(d, m, s):
    return exp(-((d - m) / s) ** 2 / 2)


CURVES = {
    "FSH": (lambda d: 0.25 + 0.33 * g(d, 3.5, 3) + 0.6 * g(d, PEAK, 0.8) - 0.12 * g(d, 22, 4)
            + 0.15 * g(d, 29, 2), BLUE, "6 3"),
    "LH": (lambda d: 0.12 + 0.05 * g(d, 10, 5) + g(d, PEAK, 0.75), RED, ""),
    "Oestradiol": (lambda d: 0.08 + 0.25 * g(d, 10.5, 2.6) + 0.85 * g(d, 13.8, 1.5)
                   + 0.5 * g(d, 22, 3), OCHRE, "8 3 2 3"),
    "Progesterone": (lambda d: 0.03 + g(d, 22, 2.9) * (d > 8), GREEN, ""),
}

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(tx, ty, s, anchor="middle", extra=""):
    out.append(f'<text x="{tx}" y="{ty}" text-anchor="{anchor}"{extra}>{s}</text>')


def panel(top, height, names):
    base = top + height
    out.append(f'<path d="M{X0} {top}V{base}H{X1}" fill="none" stroke="{INK}"/>')
    for n in names:
        f, col, dash = CURVES[n]
        days = [i * LEN / 112 for i in range(113)]
        top_v = max(f(d) for d in days)
        pts = " ".join(f"{x(d)},{round(base - 0.92 * height * f(d) / top_v)}" for d in days)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.4"{da}/>')


def band(top, spans):
    for a, b, label, col in spans:
        out.append(f'<rect x="{x(a)}" y="{top}" width="{x(b) - x(a)}" height="24" fill="{col}" '
                   f'fill-opacity="0.18" stroke="{col}"/>')
        text((x(a) + x(b)) // 2, top + 16, label)


text(12, 40, "Pituitary", "start", ' font-weight="bold"')
text(12, 58, "LH (solid)", "start", f' fill="{RED}"')
text(12, 76, "FSH (dashed)", "start", f' fill="{BLUE}"')
text(12, 178, "Ovary", "start", ' font-weight="bold"')
text(12, 196, "Oestradiol", "start", f' fill="{OCHRE}"')
text(12, 210, "(dash-dot)", "start", f' fill="{OCHRE}"')
text(12, 230, "Progesterone", "start", f' fill="{GREEN}"')
text(12, 244, "(solid)", "start", f' fill="{GREEN}"')
panel(30, 105, ["FSH", "LH"])
panel(160, 105, ["Oestradiol", "Progesterone"])
out.append(f'<path d="M{x(OV)} 30V384" stroke="{INK}" stroke-dasharray="3 3"/>')
text(x(OV) + 6, 24, "ovulation", "start")
text(12, 302, "Ovarian cycle", "start")
band(286, [(0, OV, "follicular phase", OCHRE), (OV, LEN, "luteal phase", GREEN)])
text(12, 340, "Endometrium", "start")
band(324, [(0, BLEED, "menses", RED), (BLEED, OV, "proliferative", OCHRE), (OV, LEN, "secretory", GREEN)])
out.append(f'<path d="M{X0} 384H{X1}" stroke="{INK}"/>')
for d in range(0, 29, 7):
    out.append(f'<path d="M{x(d)} 384v5" stroke="{INK}"/>')
    text(x(d), 403, d)
text((X0 + X1) // 2, 420, "days since bleeding began")
text(X0, 436, "Schematic: every curve is scaled to its own maximum.", "start", ' font-size="11"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
