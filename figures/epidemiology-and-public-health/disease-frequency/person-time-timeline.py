"""Follow-up of eight people in a hypothetical five-year cohort, and the person-time each contributes.

Each bar runs from the person's entry to the first of: onset of the condition, loss to
follow-up, death from another cause, or the end of the study. Only time at risk counts, so the
bar stops at onset. The script adds up the person-time and computes the incidence rate.
Used by content/epidemiology-and-public-health/disease-frequency/incidence-rate-and-person-time.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/epidemiology-and-public-health/disease-frequency/person-time-timeline.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 400
END = 5.0  # years of follow-up in the study
# name, entry (years), exit (years), how follow-up ended
PEOPLE = [
    ("A", 0.0, 2.0, "onset"),
    ("B", 0.0, 5.0, "end"),
    ("C", 1.0, 3.5, "lost"),
    ("D", 0.0, 4.0, "onset"),
    ("E", 2.0, 5.0, "end"),
    ("F", 0.0, 1.5, "died"),
    ("G", 0.5, 3.0, "onset"),
    ("H", 0.0, 5.0, "end"),
]
X0, X1, YTOP, ROW = 60, 470, 46, 30


def px(t):
    return round(X0 + t / END * (X1 - X0))


def marker(kind, x, y):
    if kind == "onset":
        return f'<circle cx="{x}" cy="{y}" r="6" fill="{RED}"/>'
    if kind == "lost":
        return f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" fill="white" stroke="{OCHRE}" stroke-width="2.5"/>'
    if kind == "died":
        return f'<path d="M{x - 5} {y - 5}l10 10m0 -10l-10 10" stroke="{INK}" stroke-width="2.5"/>'
    return f'<path d="M{x} {y - 7}v14" stroke="{BLUE}" stroke-width="3"/>'


cases = sum(p[3] == "onset" for p in PEOPLE)
total = sum(b - a for _, a, b, _ in PEOPLE)
rate = cases / total
print(f"{cases} cases / {total} person-years = {rate:.4f} per person-year")

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
o.append(f'<text x="{X1 + 70}" y="{YTOP - 22}" text-anchor="middle" font-weight="bold">person-years</text>')
for i, (name, a, b, how) in enumerate(PEOPLE):
    y = YTOP + i * ROW
    o.append(f'<text x="{X0 - 14}" y="{y + 4}" text-anchor="end" font-weight="bold">{name}</text>')
    o.append(f'<path d="M{X0} {y}H{X1}" stroke="{INK}" stroke-opacity="0.2"/>')
    o.append(f'<path d="M{px(a)} {y}H{px(b)}" stroke="{GREEN}" stroke-width="8"/>')
    o.append(marker(how, px(b), y))
    o.append(f'<text x="{X1 + 70}" y="{y + 4}" text-anchor="middle">{b - a:g}</text>')
yb = YTOP + len(PEOPLE) * ROW - 12
o.append(f'<path d="M{X1 + 30} {yb}h80" stroke="{INK}"/>')
o.append(f'<text x="{X1 + 70}" y="{yb + 18}" text-anchor="middle" font-weight="bold">{total:g}</text>')
# time axis
ya = yb + 2
o.append(f'<path d="M{X0} {ya}H{X1}" stroke="{INK}"/>')
for t in range(int(END) + 1):
    o.append(f'<path d="M{px(t)} {ya}v5" stroke="{INK}"/>')
    o.append(f'<text x="{px(t)}" y="{ya + 19}" text-anchor="middle">{t}</text>')
o.append(f'<text x="{(X0 + X1) // 2}" y="{ya + 37}" text-anchor="middle">years since the study began</text>')
# legend
yl = H - 26
items = [("onset", "onset (a case)"), ("lost", "lost to follow-up"), ("died", "died, other cause"),
         ("end", "end of study")]
x = 40
for kind, label in items:
    o.append(marker(kind, x, yl))
    o.append(f'<text x="{x + 12}" y="{yl + 4}">{label}</text>')
    x += 12 + 7 * len(label) + 40
o.append(f'<text x="{X1 + 70}" y="{yb + 46}" text-anchor="middle">{cases} cases</text>')
o.append(f'<text x="{X1 + 70}" y="{yb + 64}" text-anchor="middle">rate = {cases}/{total:g}</text>')
o.append(f'<text x="{X1 + 70}" y="{yb + 82}" text-anchor="middle">= {rate:.3f} per person-year</text>')
o.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n")
