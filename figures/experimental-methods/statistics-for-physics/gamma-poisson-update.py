"""Bayesian update of a counting rate: prior, likelihood and posterior.

Prior: gamma density with shape 4 and rate parameter 2 h (mean 2.0 per hour, standard deviation
1.0). Data: 18 counts in 6 h, so the likelihood is proportional to exp(-6 r) (6 r)^18, drawn
scaled to unit area. Posterior: gamma with shape 22 and rate parameter 8 h. The shaded region is
the central 95 % credible interval, found by numerical integration of the posterior.
Used by content/experimental-methods/statistics-for-physics/bayesian-methods.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/statistics-for-physics/gamma-poisson-update.py
"""
from math import exp, lgamma, log
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 350
X0, X1, TOP, BOT = 60, 660, 25, 295
R_MAX, P_MAX = 6.0, 0.75


def gamma_pdf(r, shape, rate):
    if r <= 0:
        return 0.0
    return exp(shape * log(rate) + (shape - 1) * log(r) - rate * r - lgamma(shape))


def quantile(q, shape, rate, step=1e-4):
    """Value below which the gamma density holds the probability q (midpoint rule)."""
    total, r = 0.0, 0.0
    while total < q:
        total += gamma_pdf(r + step / 2, shape, rate) * step
        r += step
    return r


def px(r):
    return X0 + r / R_MAX * (X1 - X0)


def py(p):
    return BOT - p / P_MAX * (BOT - TOP)


def curve(shape, rate, a=0.0, b=R_MAX, n=100):
    rs = [a + (b - a) * i / n for i in range(n + 1)]
    return " ".join(f"{px(r):.1f},{py(gamma_pdf(r, shape, rate)):.1f}" for r in rs)


lo, hi = quantile(0.025, 22, 8), quantile(0.975, 22, 8)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<polygon points="{px(lo):.1f},{BOT} {curve(22, 8, lo, hi, 50)} {px(hi):.1f},{BOT}" '
       f'fill="{RED}" fill-opacity="0.16"/>',
       f'<path d="M{X0} {TOP}V{BOT}H{X1}" fill="none" stroke="{INK}"/>']
rows = [(4, 2, GREEN, "7 4", "prior: 2.0 ± 1.0 per hour"),
        (19, 6, BLUE, "2 4", "likelihood: 18 counts in 6 h (scaled to unit area)"),
        (22, 8, RED, "", "posterior: 2.75 ± 0.59 per hour")]
for k, (shape, rate, color, dash, label) in enumerate(rows):
    style = f'stroke="{color}" stroke-width="2.4"' + (f' stroke-dasharray="{dash}"' if dash else "")
    out.append(f'<polyline points="{curve(shape, rate)}" fill="none" {style}/>')
    y = 32 + 21 * k
    out.append(f'<path d="M430 {y}h34" {style}/><text x="472" y="{y + 5}">'
               f'{label.split(" (")[0]}</text>')
for r in range(int(R_MAX) + 1):
    out.append(f'<path d="M{px(r):.1f} {BOT}v4" stroke="{INK}"/>'
               f'<text x="{px(r):.1f}" y="{BOT + 19}" text-anchor="middle">{r}</text>')
for p in (0, 0.2, 0.4, 0.6):
    out.append(f'<path d="M{X0} {py(p):.1f}h-4" stroke="{INK}"/>'
               f'<text x="{X0 - 8}" y="{py(p) + 5:.1f}" text-anchor="end">{p:g}</text>')
out.append(f'<text x="{px(2.8):.1f}" y="{py(0.12):.1f}" text-anchor="middle">95 %</text>')
out.append(f'<text x="{px(2.8):.1f}" y="{py(0.06):.1f}" text-anchor="middle">'
           f'{lo:.2f} to {hi:.2f}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{BOT + 42}" text-anchor="middle">'
           'rate r (counts per hour)</text>')
out.append(f'<text transform="translate(17 {(TOP + BOT) / 2}) rotate(-90)" text-anchor="middle">'
           'probability density (hours)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
