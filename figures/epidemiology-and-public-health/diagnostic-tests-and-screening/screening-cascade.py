"""What happens to 100 000 people invited to one round of an invented screening programme.

Uptake 60 %, prevalence of detectable disease 0.4 % (the same in those who come and those who do
not), sensitivity 0.75, specificity 0.95. Top: the flow. Bottom: the 400 people with the disease.
Used by content/epidemiology-and-public-health/diagnostic-tests-and-screening/screening-programmes.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/diagnostic-tests-and-screening/screening-cascade.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
N, U, P, SE, SP = 100000, 0.60, 0.004, 0.75, 0.95
tested = round(N * U)
ill = round(tested * P)
tp, fp = round(SE * ill), round((1 - SP) * (tested - ill))
fn, tn = ill - tp, tested - ill - fp
allill = round(N * P)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">'
     f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
     f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']
sp = lambda n: f"{n:,}".replace(",", " ")


def text(x, y, s, anchor="middle", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{c}"{extra}>{s}</text>')


def box(x, y, w, title, n, c=INK, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="46" rx="6" fill="white" stroke="{c}" stroke-width="1.8"{d}/>')
    text(x + w // 2, y + 19, title)
    text(x + w // 2, y + 36, n, c=c, extra=' font-weight="bold"')


def arrow(d):
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.5" marker-end="url(#a)"/>')


box(10, 80, 110, "invited", sp(N))
box(170, 40, 120, "tested", sp(tested))
box(170, 140, 120, "do not come", sp(N - tested), INK, "4 3")
box(345, 15, 125, "test positive", sp(tp + fp), OCHRE)
box(345, 95, 125, "test negative", sp(tn + fn), BLUE)
box(530, 3, 140, "have the disease", sp(tp), GREEN)
box(530, 58, 140, "false positives", sp(fp), RED)
box(530, 113, 140, "falsely reassured", sp(fn), RED)
box(530, 168, 140, "correctly negative", sp(tn), BLUE)
for d in ("M120 95L167 67", "M120 111L167 158", "M290 57L342 41", "M290 69L342 112", "M470 32L527 27",
          "M470 46L527 74", "M470 114L527 133", "M470 126L527 184"):
    arrow(d)
text(407, 78, f"predictive value {100 * tp / (tp + fp):.1f} %", extra=' font-size="11"')

text(340, 252, f"The same round seen from the {allill} people who have the disease", extra=' font-weight="bold"')
x = 40
for n, c, op, s in ((tp, GREEN, .45, "found"), (fn, RED, .45, "missed"), (allill - tp - fn, "#999999", .25, "never tested")):
    w = round(600 * n / allill)
    o.append(f'<rect x="{x}" y="270" width="{w}" height="44" fill="{c}" fill-opacity="{op}" stroke="{INK}"/>')
    text(x + w // 2, 288, n, extra=' font-weight="bold"')
    text(x + w // 2, 304, s)
    text(x + w // 2, 333, f"{100 * n / allill:.0f} %")
    x += w
text(340, 368, "share found = uptake × sensitivity = 0.60 × 0.75 = 0.45")
text(340, 390, "invented programme", extra=' font-size="11"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
print(tested, ill, tp, fp, fn, tn, tp / (tp + fp), .0015 / (.0015 + .05 * .998), 1 - .95**10)
