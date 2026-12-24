"""Why most positives can be false when a condition is rare.

Invented test with sensitivity 0.90 and specificity 0.95. Left: 10,000 people at prevalence 1 %
split into the four groups. Right: positive and negative predictive value against prevalence.

Used by content/epidemiology-and-public-health/diagnostic-tests-and-screening/predictive-values.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/epidemiology-and-public-health/diagnostic-tests-and-screening/predictive-values-prevalence.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 340
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="start", fill=INK, extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{fill}"{extra}>{s}</text>')


def path(d, stroke=INK, width=1, dash="", extra=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{width}"{dash}{extra}/>')


def line(points, stroke, dash="", width=2):
    path("M" + "L".join(f"{x} {y}" for x, y in points), stroke, width, dash)

SE, SP, P, N = 0.90, 0.95, 0.01, 10000


def ppv(p):
    return SE * p / (SE * p + (1 - SP) * (1 - p))


def npv(p):
    return SP * (1 - p) / (SP * (1 - p) + (1 - SE) * p)


ill, well = round(N * P), round(N * (1 - P))
tp, tn = round(SE * ill), round(SP * well)
fn, fp = ill - tp, well - tn


def box(x, y, w, h, lines, col, dash=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="none" stroke="{col}" '
               f'stroke-width="2"{dash}/>')
    for i, s in enumerate(lines):
        text(x + w // 2, y + 17 + 15 * i, s, "middle", col if i else INK, "" if i else ' font-weight="bold"')


text(14, 22, "10 000 people, prevalence 1 %", extra=' font-weight="bold"')
box(118, 38, 100, 28, [f"{N}"], INK)
path("M150 66L88 98M186 66L248 98")
box(34, 100, 108, 42, [f"{ill}", "condition"], RED)
box(194, 100, 108, 42, [f"{well}", "no condition"], BLUE, "6 3")
path("M70 142L44 178M106 142L126 178M230 142L208 178M266 142L290 178")
box(8, 180, 72, 42, [f"{tp}", "test +"], RED)
box(90, 180, 72, 42, [f"{fn}", "test −"], RED)
box(172, 180, 72, 42, [f"{fp}", "test +"], BLUE, "6 3")
box(254, 180, 72, 42, [f"{tn}", "test −"], BLUE, "6 3")
text(14, 256, f"All positives: {tp} + {fp} = {tp + fp}")
text(14, 274, f"PPV = {tp} / {tp + fp} = {tp / (tp + fp):.3f}", extra=' font-weight="bold"')
text(14, 300, f"All negatives: {tn} + {fn} = {tn + fn}")
text(14, 318, f"NPV = {tn} / {tn + fn} = {tn / (tn + fn):.3f}", extra=' font-weight="bold"')

X0, X1, Y0, Y1 = 400, 660, 280, 50


def px(p):        # log scale, 0.1 % to 100 %
    return round(X0 + (log10(p) + 3) / 3 * (X1 - X0))


def py(v):
    return round(Y0 - v * (Y0 - Y1))


text(366, 22, "Predictive value against prevalence", extra=' font-weight="bold"')
path(f"M{X0} {Y1}V{Y0}H{X1}")
for p, s in ((0.001, "0.1 %"), (0.01, "1 %"), (0.1, "10 %"), (1, "100 %")):
    path(f"M{px(p)} {Y0}v4")
    text(px(p), Y0 + 18, s, "middle")
for i in range(6):
    path(f"M{X0 - 4} {py(i / 5)}h4")
    text(X0 - 8, py(i / 5) + 4, f"{i / 5:.1f}", "end")
text((X0 + X1) // 2, Y0 + 40, "prevalence (logarithmic scale)", "middle")
ps = [10 ** (-3 + 3 * i / 60) for i in range(60)] + [0.93, 0.96, 0.98, 0.99, 0.9999]
line([(px(p), py(ppv(p))) for p in ps], RED)
line([(px(p), py(npv(p))) for p in ps], BLUE, "7 4")
text(px(0.0015), py(0.93), "NPV", "start", BLUE)
text(px(0.013), py(0.42), "PPV", "end", RED)
for p in (0.01, 0.1, 0.2):
    out.append(f'<circle cx="{px(p)}" cy="{py(ppv(p))}" r="4" fill="{RED}"/>')
    text(px(p) + 9, py(ppv(p)) + 8, f"{ppv(p):.2f}")
    print(p, round(ppv(p), 4), round(npv(p), 4))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
