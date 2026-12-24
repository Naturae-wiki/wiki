"""Why a survey finds long illnesses: equal incidence, different duration.

Two invented groups with the same onsets (one new case every 4 months in each group, at the same
moments). Illness lasts 18 months in the exposed and 6 months in the unexposed. A survey on one day
(vertical line) finds the people whose episode crosses it.
Used by content/epidemiology-and-public-health/study-designs/cross-sectional-studies.md.

Writes a small hand-built SVG next to this script.
Run: python figures/epidemiology-and-public-health/study-designs/survey-and-duration.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 385
ONSETS = [1.5 + 4 * k for k in range(9)]             # months
SURVEY, END = 30, 40
DUR = {"exposed": 18, "unexposed": 6}
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
X0, X1 = 130, 540
tx = lambda t: round(X0 + t / END * (X1 - X0))


def text(x, y, s, anchor="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{c}"{extra}>{s}</text>')


BOLD = ' font-weight="bold"'
text(tx(SURVEY), 18, "day of the survey", "middle", GREEN, BOLD)
for g, y0, c in (("exposed", 40, RED), ("unexposed", 195, BLUE)):
    found = 0
    for k, t in enumerate(ONSETS):
        y = y0 + 14 * k
        e = t + DUR[g]
        hit = t <= SURVEY < e
        found += hit
        d = "" if hit else ' stroke-dasharray="3 3"'
        o.append(f'<path d="M{tx(t)} {y}H{tx(min(e, END))}" stroke="{c}" stroke-width="{6 if hit else 2}"{d}/>'
                 f'<circle cx="{tx(t)}" cy="{y}" r="4" fill="white" stroke="{c}" stroke-width="1.5"/>')
        if e > END:
            o.append(f'<path d="M{tx(END)} {y - 5}l8 5l-8 5z" fill="{c}"/>')
    text(12, y0 + 46, g, c=c, extra=BOLD)
    text(12, y0 + 62, f"illness lasts")
    text(12, y0 + 77, f"{DUR[g]} months")
    text(566, y0 + 46, f"onsets: {len(ONSETS)}")
    text(566, y0 + 64, f"found ill: {found}", c=c, extra=BOLD)
o.append(f'<path d="M{tx(SURVEY)} 25V322" stroke="{GREEN}" stroke-width="2"/>')
o.append(f'<path d="M{X0} 325H{X1}" stroke="{INK}" stroke-width="1.3"/>')
for m in range(0, END + 1, 10):
    o.append(f'<path d="M{tx(m)} 325v4" stroke="{INK}"/>')
    text(tx(m), 342, m, "middle")
text(tx(20), 359, "time / months", "middle")
text(340, 378, "circle: onset; thick solid bar: ill on the day of the survey; thin dashed bar: missed", "middle",
     extra=' font-size="11"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
