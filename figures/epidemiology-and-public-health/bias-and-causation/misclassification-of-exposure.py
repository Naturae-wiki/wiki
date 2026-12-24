"""Recorded against true proportion exposed, for an imperfect classification of exposure.

recorded = sensitivity * true + (1 - specificity) * (1 - true). Left: the same errors in cases and
controls. Right: cases remember better. All proportions are invented.

Used by content/epidemiology-and-public-health/bias-and-causation/information-bias.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/bias-and-causation/misclassification-of-exposure.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def circle(x, y, r=6, fill="white", c=INK):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="1.5"/>')


def square(x, y, fill, r=6):
    o.append(f'<rect x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')


odds = lambda p: p / (1 - p)
rec = lambda p, se, sp: se * p + (1 - sp) * (1 - p)
S = 230                                                   # side of each plot, for proportions 0 to 0.6
Y0 = 310


def panel(x0, head, cases, controls, case_err, control_err):
    px = lambda p: round(x0 + S * p / 0.6)
    py = lambda p: round(Y0 - S * p / 0.6)
    title(x0 + S // 2, 26, head)
    path(f"M{x0} {Y0 - S - 10}V{Y0}H{x0 + S + 10}")
    for i in range(0, 7, 2):
        path(f"M{px(i / 10)} {Y0}v5M{x0 - 5} {py(i / 10)}h5", INK, 1.2)
        text(px(i / 10), Y0 + 19, f"{i / 10:g}", "middle")
        text(x0 - 9, py(i / 10) + 4, f"{i / 10:g}", "end")
    text(x0 + S // 2, Y0 + 40, "true proportion exposed", "middle")
    path(f"M{x0} {Y0}L{px(0.6)} {py(0.6)}", INK, 1.2, "none", ' stroke-dasharray="3 4"')
    for err, c in {control_err: BLUE, case_err: RED if case_err != control_err else INK}.items():
        path(f"M{px(0)} {py(rec(0, *err))}L{px(0.6)} {py(rec(0.6, *err))}", c, 2.2)
    a, b = rec(cases, *case_err), rec(controls, *control_err)
    circle(px(controls), py(b), 6, BLUE)
    square(px(cases), py(a), RED)
    return px, py, a, b


px, py, a, b = panel(70, "Same errors in both groups", 0.5, 0.25, (0.8, 0.9), (0.8, 0.9))
text(px(0.25) + 12, py(b) + 14, f"controls {b:.3f}", "start", BLUE)
text(px(0.5) + 11, py(a) + 14, f"cases {a:.3f}", "start", RED)
text(px(0.3), py(0.52), "perfect record", "middle", INK)
path(f"M{px(0.36)} {py(0.5)}L{px(0.425)} {py(0.44)}", INK, 0.8)
text(185, 374, f"true odds ratio {odds(.5) / odds(.25):.2f}, recorded {odds(a) / odds(b):.2f}", "middle", INK, ' font-weight="bold"')
px, py, a, b = panel(390, "Cases remember better", 0.25, 0.25, (0.95, 0.95), (0.75, 0.95))
text(px(0.25) - 12, py(a) - 8, f"cases {a:.3f}", "end", RED)
text(px(0.25) + 10, py(b) + 18, f"controls {b:.3f}", "start", BLUE)
text(px(0.6) + 6, py(rec(.6, .95, .95)) + 4, "cases", "start", RED, ' font-size="11"')
text(px(0.6) + 3, py(rec(.6, .75, .95)) + 9, "controls", "start", BLUE, ' font-size="11"')
text(505, 374, f"true odds ratio 1.00, recorded {odds(a) / odds(b):.2f}", "middle", INK, ' font-weight="bold"')
o.append(f'<text transform="translate(22 {Y0 - S // 2}) rotate(-90)" text-anchor="middle">recorded proportion exposed</text>')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
