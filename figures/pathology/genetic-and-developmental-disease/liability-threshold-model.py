"""Liability threshold model: the population and the siblings of affected people.

Both panels use the same liability axis, in standard deviations of the general population. Top: the
general population, a standard normal curve; the threshold T is placed so that the tail beyond it
equals the prevalence K = 1 %. Bottom: full siblings of affected people when the heritability of
liability is 0.8 and no environment is shared, so that the correlation r between siblings is 0.4.
Their curve is the exact conditional density, integrated numerically, not a shifted normal curve.
The affected fractions and mean printed in the figure are computed here.
Used by content/pathology/genetic-and-developmental-disease/multifactorial-disease.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/pathology/genetic-and-developmental-disease/liability-threshold-model.py
"""
from math import sqrt
from pathlib import Path
from statistics import NormalDist

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 430
X0, X1, U0, U1 = 60, 640, -4.0, 5.0
BASES, HEIGHT = (190, 365), 130
K, H2 = 0.01, 0.8
R = H2 / 2
N = NormalDist()
T = N.inv_cdf(1 - K)
STEPS = [T + (j + 0.5) * 0.02 for j in range(300)]


def population(u):
    return N.pdf(u)


def siblings(u):
    """Density of a sibling's liability given that the index person lies above T."""
    s = sqrt(1 - R * R)
    return N.pdf(u) * (1 - N.cdf((T - R * u) / s)) / K


def recurrence():
    s = sqrt(1 - R * R)
    return sum(N.pdf(x) * (1 - N.cdf((T - R * x) / s)) * 0.02 for x in STEPS) / K


def px(u):
    return round(X0 + (u - U0) / (U1 - U0) * (X1 - X0))


def curve(f, a, b, base, n=70):
    return " ".join(f"{px(a + (b - a) * i / n)},{round(base - f(a + (b - a) * i / n) / 0.42 * HEIGHT)}"
                    for i in range(n + 1))


shift = R * N.pdf(T) / K
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       'stroke-linejoin="round">']
rows = [(population, BLUE, K, 0.0, "General population"),
        (siblings, OCHRE, recurrence(), shift, "Siblings of affected people")]
for (f, col, frac, mean, name), base in zip(rows, BASES):
    out.append(f'<polygon points="{px(T)},{base} {curve(f, T, U1, base, 30)} {px(U1)},{base}" '
               f'fill="{RED}" fill-opacity="0.75"/>')
    out.append(f'<polyline points="{curve(f, U0, U1, base)}" fill="none" stroke="{col}" '
               'stroke-width="2"/>')
    out.append(f'<path d="M{X0} {base}H{X1}" stroke="{INK}"/>')
    out.append(f'<path d="M{px(mean)} {base}V{round(base - f(mean) / 0.42 * HEIGHT)}" '
               f'stroke="{col}" stroke-dasharray="3 3"/>')
    out.append(f'<text x="{X0}" y="{base - 112}" font-weight="bold" fill="{col}">{name}</text>')
    out.append(f'<text x="{X0}" y="{base - 95}">mean liability {mean:.2f}</text>')
    out.append(f'<text x="{px(T) + 62}" y="{base - 60}" fill="{RED}" font-weight="bold">'
               f'{100 * frac:.1f} % affected</text>')
    out.append(f'<path d="M{px(T) + 58} {base - 58}L{px(T) + 14} {base - 6}" stroke="{RED}"/>')
out.append(f'<path d="M{px(T)} 40V{BASES[1]}" stroke="{INK}" stroke-dasharray="7 4" '
           'stroke-width="1.5"/>')
out.append(f'<text x="{px(T)}" y="30" text-anchor="middle">threshold T = {T:.2f}</text>')
ticks = "".join(f"M{px(u)} {b}v4" for u in range(-4, 6) for b in BASES)
out.append(f'<path d="{ticks}" stroke="{INK}"/><g text-anchor="middle">')
for u in range(-4, 6):
    out.append(f'<text x="{px(u)}" y="{BASES[1] + 18}">{str(u).replace("-", "−")}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{BASES[1] + 42}">liability, in standard deviations of '
           'the general population</text></g></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
