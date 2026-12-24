"""Where each level of prevention acts along the course of a disease, and what it changes.

Top: schematic course of a disease with the levels placed on it. Bottom: invented model population
of 100,000: cases and deaths = N r [s fe + (1 - s) fl], with risk r, share found early s, and
fatality fe (found early) or fl (found late).

Used by content/epidemiology-and-public-health/public-health/levels-of-prevention.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/epidemiology-and-public-health/public-health/levels-of-prevention-timeline.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="start", fill=INK, extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{fill}"{extra}>{s}</text>')


def path(d, stroke=INK, width=1, dash="", extra=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{width}"{dash}{extra}/>')


def line(points, stroke, dash="", width=2):
    path("M" + "L".join(f"{x} {y}" for x, y in points), stroke, width, dash)

# ---------- timeline ----------
Y = 96
X = (20, 180, 340, 500, 660)
STAGES = (("no risk factor", INK), ("at risk, no disease", GREEN), ("disease, no symptoms", OCHRE),
          ("symptoms", RED))
text(20, 22, "Course of a disease over time", extra=' font-weight="bold"')
for i, (name, col) in enumerate(STAGES):
    out.append(f'<rect x="{X[i]}" y="{Y - 16}" width="160" height="32" fill="{col}" fill-opacity="0.12" '
               f'stroke="{col}"/>')
    text(X[i] + 80, Y + 4, name, "middle")
for x, s in ((180, "exposure"), (340, "onset"), (500, "usual diagnosis")):
    path(f"M{x} 58V{Y + 24}", INK, 1.5)
    text(x, 50, s, "middle")
for i, (name, act, col) in enumerate((("PRIMORDIAL", "keep risk factors away", INK),
                                      ("PRIMARY", "prevent onset", GREEN),
                                      ("SECONDARY", "find and treat early", OCHRE),
                                      ("TERTIARY", "limit the harm", RED))):
    x = X[i] + 80
    path(f"M{x} 138V118M{x - 5} 124L{x} 117L{x + 5} 124", col, 2)
    text(x, 155, name, "middle", col, ' font-weight="bold"')
    text(x, 171, act, "middle")

# ---------- model ----------
N = 100000


def model(r, s, fl, fe=0.1):
    cases = N * r
    return round(cases), round(cases * (s * fe + (1 - s) * fl))


ROWS = (("no programme", model(0.02, 0.2, 0.5), INK),
        ("primary: risk 2 % to 1.5 %", model(0.015, 0.2, 0.5), GREEN),
        ("secondary: found early 20 % to 60 %", model(0.02, 0.6, 0.5), OCHRE),
        ("tertiary: late fatality 50 % to 40 %", model(0.02, 0.2, 0.4), RED),
        ("all three together", model(0.015, 0.6, 0.4), BLUE))
text(20, 212, "Invented population of 100 000: cases (outline) and deaths (filled)", extra=' font-weight="bold"')
BX, SCALE = 270, 300 / 2000
for i, (name, (cases, deaths), col) in enumerate(ROWS):
    y = 228 + 33 * i
    text(BX - 10, y + 15, name, "end")
    out.append(f'<rect x="{BX}" y="{y}" width="{round(cases * SCALE)}" height="22" fill="none" stroke="{col}" '
               f'stroke-width="1.5"/>')
    out.append(f'<rect x="{BX}" y="{y}" width="{round(deaths * SCALE)}" height="22" fill="{col}" '
               f'fill-opacity="0.75"/>')
    text(BX + round(cases * SCALE) + 8, y + 15, f"{cases}, {deaths}")
    print(name, cases, deaths)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
