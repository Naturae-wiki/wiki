"""How strong an unmeasured confounder must be to explain a whole association by itself.

Each curve joins the pairs (gamma, k) for which the greatest possible distortion,
gamma*k/(gamma + k - 1), equals an observed rate ratio: 1.3, 3 (chosen as examples) and 14.6
(lung cancer deaths, smokers against non-smokers, 249 and 17 per 100 000 per year). Log axes.
Used by content/epidemiology-and-public-health/bias-and-causation/bradford-hill-criteria.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/bias-and-causation/confounder-strength-needed.py
"""
from math import exp, log, log10, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 430
X0, X1, Y0, Y1, TOP = 80, 480, 370, 30, 200
X = lambda g: round(X0 + (X1 - X0) * log10(g) / log10(TOP))
Y = lambda k: round(Y0 - (Y0 - Y1) * log10(k) / log10(TOP))
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{c}"{extra}>{s}</text>')


for t in (1, 2, 5, 10, 20, 50, 100, 200):
    o.append(f'<path d="M{X(t)} {Y0}V{Y1}M{X0} {Y(t)}H{X1}" stroke="#ddd6c8"/>')
    text(X(t), Y0 + 18, t, "middle")
    text(X0 - 8, Y(t) + 4, t, "end")
o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
o.append(f'<path d="M{X(1)} {Y(1)}L{X(TOP)} {Y(TOP)}" stroke="{INK}" stroke-dasharray="2 4"/>')
text((X0 + X1) // 2, 412, "risk ratio of the confounder for the disease, γ", "middle")
text(22, (Y0 + Y1) // 2, "times commoner among the exposed, k", "middle",
     extra=f' transform="rotate(-90 22 {(Y0 + Y1) // 2})"')
for i, (rr, c, dash) in enumerate(((249 / 17, RED, ""), (3, OCHRE, "9 4"), (1.3, BLUE, "3 3"))):
    c0 = sqrt(rr * (rr - 1))                  # the curve is (gamma - rr)(k - rr) = rr(rr - 1)
    span = log((TOP - rr) / c0)
    pts = []
    for j in range(41):
        u = exp(span * (j / 20 - 1))
        p = f"{X(rr + c0 * u)} {Y(rr + c0 / u)}"
        if p not in pts:
            pts.append(p)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="M{"L".join(pts)}" fill="none" stroke="{c}" stroke-width="2.5"{d}/>')
    e = rr + sqrt(rr * (rr - 1))
    o.append(f'<circle cx="{X(e)}" cy="{Y(e)}" r="5" fill="{c}"/>')
    y = 60 + 62 * i
    o.append(f'<path d="M498 {y - 4}H530" stroke="{c}" stroke-width="2.5"{d}/>')
    text(538, y, f"observed {rr:.3g}", c=c, extra=' font-weight="bold"')
    text(538, y + 17, f"dot: γ = k = {e:.1f}")
    print(rr, e)
text(498, 262, "Above and right of a")
text(498, 278, "curve: strong enough to")
text(498, 294, "explain the association.")
text(498, 318, "Below or left of it:")
text(498, 334, "too weak.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
