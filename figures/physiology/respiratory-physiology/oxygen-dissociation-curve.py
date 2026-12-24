"""Oxygen dissociation curve of haemoglobin with its shifts, and oxygen content of blood.

Left: S = P^n / (P^n + P50^n) with n = 2.7 and P50 = 27 mmHg (pH 7.4, 37 C); the shifted curves
use log10 P50 = log10 27 - 0.5 (pH - 7.4) at pH 7.2 and 7.6; the last curve has n = 1 and P50 = 27.
Right: content = 1.39 Hb S + 0.0314 P (mL/L) for Hb = 150 and 75 g/L, and the dissolved part.
Used by content/physiology/respiratory-physiology/oxygen-transport-by-haemoglobin.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/physiology/respiratory-physiology/oxygen-dissociation-curve.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H, TOP, BOT = 680, 360, 50, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def axes(x0, x1, xt, ymax, yt, yl):
    px = lambda v: round(x0 + v / 120 * (x1 - x0))
    py = lambda v: round(BOT - v / ymax * (BOT - TOP))
    out.append(f'<path d="M{x0} {TOP}V{BOT}H{x1}' + "".join(f"M{px(v)} {BOT}v4" for v in xt)
               + "".join(f"M{x0} {py(v)}h-4" for v in yt) + f'" fill="none" stroke="{INK}"/>')
    for v in xt:
        text(px(v), BOT + 18, v)
    for v in yt:
        text(x0 - 8, py(v) + 4, v, "end")
    text((x0 + x1) // 2, BOT + 40, "oxygen pressure / mmHg")
    out.append(f'<text transform="translate({x0 - 42} {(TOP + BOT) // 2}) rotate(-90)" text-anchor="middle">{yl}</text>')
    return px, py


def line(pts, col, dash="", w=2.5):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append('<polyline points="' + " ".join(f"{x},{y}" for x, y in pts)
               + f'" fill="none" stroke="{col}" stroke-width="{w}"{d}/>')


def sat(p, p50=27.0, n=2.7):
    return p ** n / (p ** n + p50 ** n)


def content(p, hb):
    return 1.39 * hb * sat(p) + 0.0314 * p


P = [2.5 * i for i in range(49)]
px, py = axes(55, 365, range(0, 121, 20), 100, range(0, 101, 20), "saturation / %")
for v in (40, 100):
    out.append(f'<path d="M{px(v)} {BOT}V{TOP}" stroke="{INK}" stroke-width=".7" stroke-dasharray="1 3"/>')
for p50, n, col, dash in ((27, 1, OCHRE, "10 3 2 3"), (27 * 10 ** 0.1, 2.7, BLUE, "7 4"),
                          (27 * 10 ** -0.1, 2.7, GREEN, "2 4"), (27, 2.7, RED, "")):
    line([(px(p), py(100 * sat(p, p50, n))) for p in P], col, dash)
    print(round(p50, 1), n, [round(100 * sat(p, p50, n), 1) for p in (100, 40, 20)])
for p in (40, 100):
    out.append(f'<circle cx="{px(p)}" cy="{py(100 * sat(p))}" r="4" fill="{RED}"/>')
out.append(f'<circle cx="{px(27)}" cy="{py(50)}" r="4" fill="#fff" stroke="{RED}" stroke-width="2"/>')
text(210, 22, "how full the haemoglobin is", extra=' font-weight="bold"')
text(px(40), 42, "venous blood", extra=' font-size="11"')
text(px(100), 42, "lung", extra=' font-size="11"')
text(205, 190, "normal, pH 7.4", "start", f' fill="{RED}"')
text(205, 208, "pH 7.2: right", "start", f' fill="{BLUE}"')
text(205, 226, "pH 7.6: left", "start", f' fill="{GREEN}"')
text(205, 244, "no cooperation", "start", f' fill="{OCHRE}"')
for y, c, d in ((186, RED, ""), (204, BLUE, "7 4"), (222, GREEN, "2 4"), (240, OCHRE, "10 3 2 3")):
    out.append(f'<path d="M172 {y}h28" stroke="{c}" stroke-width="2.5"' + (f' stroke-dasharray="{d}"' if d else "") + "/>")

qx, qy = axes(435, 665, range(0, 121, 20), 250, range(0, 251, 50), "oxygen content / (mL/L)")
for hb, col, dash in ((150, RED, ""), (75, BLUE, "7 4")):
    line([(qx(p), qy(content(p, hb))) for p in P], col, dash)
line([(qx(0), qy(0)), (qx(120), qy(0.0314 * 120))], INK, "2 3", 2)
text(550, 22, "how much oxygen the blood holds", extra=' font-weight="bold"')
text(660, qy(218), "haemoglobin 150 g/L", "end", f' fill="{RED}"')
text(660, qy(117), "haemoglobin 75 g/L", "end", f' fill="{BLUE}"')
text(660, qy(12), "dissolved only", "end")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
