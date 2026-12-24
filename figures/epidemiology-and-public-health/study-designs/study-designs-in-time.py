"""Five study designs compared by who sets the exposure, how people are chosen and when E and O are seen.

Schematic. E = exposure (square), O = outcome (circle). A solid arrow means people are followed
forward in real time; a dashed line means the information about the past comes from records or memory.
The dotted vertical line is the moment the study starts.

Used by content/epidemiology-and-public-health/study-designs/epidemiological-study-designs.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/epidemiology-and-public-health/study-designs/study-designs-in-time.py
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

PAST, NOW, FUT = 370, 470, 600
text(14, 24, "Design", extra=' font-weight="bold"')
text(156, 24, "People are chosen by", extra=' font-weight="bold"')
for x, s in ((PAST, "past"), (NOW, "study starts"), (FUT, "future")):
    text(x, 24, s, "middle", extra=' font-weight="bold"')
path(f"M{NOW} 34V340", INK, 1, "2 3")


def e(x, y, label="E"):
    out.append(f'<rect x="{x - 11}" y="{y - 11}" width="22" height="22" fill="#fff" stroke="{BLUE}" stroke-width="2"/>')
    text(x, y + 4, label, "middle", BLUE, ' font-weight="bold"')


def o(x, y):
    out.append(f'<circle cx="{x}" cy="{y}" r="12" fill="#fff" stroke="{RED}" stroke-width="2"/>')
    text(x, y + 4, "O", "middle", RED, ' font-weight="bold"')


def arrow(x1, x2, y, dash=""):
    path(f"M{x1} {y}H{x2}", INK, 1.5, dash)
    s = 1 if x2 > x1 else -1
    path(f"M{x2 - 7 * s} {y - 5}L{x2} {y}L{x2 - 7 * s} {y + 5}", INK, 1.5)


ROWS = (("Randomised trial", "chance sets exposure", "trial"),
        ("Cohort", "exposure", "cohort"),
        ("Historical cohort", "past exposure, records", "hist"),
        ("Case-control", "outcome", "cc"),
        ("Cross-sectional", "neither: one sample", "cross"))
y0 = 64
for i, (name, by, kind) in enumerate(ROWS):
    y = y0 + 60 * i
    path(f"M14 {y + 30}H666", INK, 0.5)
    text(14, y + 4, name, fill=GREEN if i == 0 else INK, extra=' font-weight="bold"')
    text(156, y + 4, by)
    if kind in ("trial", "cohort"):
        arrow(NOW + 14, FUT - 16, y)
        e(NOW, y)
        o(FUT, y)
    if kind == "trial":
        text((NOW + FUT) // 2, y - 7, "follow", "middle", extra=' font-size="11"')
    if kind == "hist":
        arrow(PAST + 14, NOW - 16, y, "5 3")
        e(PAST, y)
        o(NOW, y)
        text((PAST + NOW) // 2, y - 7, "records", "middle", extra=' font-size="11"')
    if kind == "cc":
        arrow(NOW - 14, PAST + 15, y, "5 3")
        e(PAST, y)
        o(NOW, y)
        text((PAST + NOW) // 2, y - 7, "look back", "middle", extra=' font-size="11"')
    if kind == "cross":
        e(NOW - 14, y)
        o(NOW + 14, y)
        text(NOW + 36, y + 4, "same moment")
text(14, 364, "First row: experimental, the investigator assigns E. Other rows: observational, E is only recorded.")
text(14, 384, "E = exposure, O = outcome. Solid arrow: followed forward. Dashed arrow: past reconstructed.")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
