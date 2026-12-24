"""From harmless self-reactivity to autoimmune disease, and what an HLA risk type means in numbers.

Carrier risk p1 and non-carrier risk p0 solve q*p1 + (1-q)*p0 = P with odds ratio OR,
for prevalence P = 1 %, carrier share q = 30 % (assumed) and OR = 12.
Used by content/immunology/immune-disorders/autoimmunity.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/immune-disorders/autoimmunity-causes.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 440
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}">',
     f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
     f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, c=INK, anchor="start", bold=False, size=11):
    o.append(f'<text x="{x}" y="{y}"' + (f' fill="{c}"' if c != INK else "")
             + (f' text-anchor="{anchor}"' if anchor != "start" else "")
             + (' font-weight="bold"' if bold else "") + (f' font-size="{size}"' if size != 11 else "") + f'>{s}</text>')


def path(d, c=INK, w=1.6, dash="", fill="none", arrow=False):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else "")
             + (' marker-end="url(#a)"' if arrow else "") + "/>")


def box(x, y, w, h, c, op=0.1):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.5"/>')


def cell(x, y, r, c, op=0.18):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.6"/>')


def ab(x, y, c=BLUE, up=True, s=1):
    """A Y-shaped antibody; (x, y) is the foot of the stem, arms point up (or down)."""
    k = -s if up else s
    path(f"M{x} {y}V{y + 9 * k}M{x} {y + 9 * k}L{x - 7 * s} {y + 17 * k}M{x} {y + 9 * k}L{x + 7 * s} {y + 17 * k}", c, 2.2)


text(8, 20, "Three things usually have to meet", INK, "start", True, 12)
for x, c, a, b, d in ((8, BLUE, "Genes", "HLA type, PTPN22,", "many weak variants"), (178, OCHRE, "Environment", "infection, smoke,", "altered self proteins"),
                      (348, GREEN, "Weak control", "gaps in thymus test,", "Treg cells, brakes")):
    box(x, 32, 154, 60, c, 0.12)
    text(x + 77, 50, a, c, "middle", True, 13)
    text(x + 77, 67, b, INK, "middle")
    text(x + 77, 82, d, INK, "middle")
path("M85 92V116H250", INK)
path("M425 92V116H260", INK)
path("M255 92V128", arrow=True)
box(130, 130, 250, 40, RED, 0.12)
text(255, 147, "Self-reactive T and B cells activated", RED, "middle", True)
text(255, 162, "(present, usually quiet, in everybody)", INK, "middle")
path("M255 170V192", arrow=True)
box(130, 194, 250, 26, RED, 0.12)
text(255, 211, "Tissue damage", RED, "middle", True)
path("M380 207H444V150H384", RED, 2.2, "7 3", arrow=True)
text(452, 160, "self antigen cannot be cleared;", RED)
text(452, 175, "damage sets more free, and new", RED)
text(452, 190, "targets join: epitope spreading", RED)
text(518, 50, "None of the three is", INK)
text(518, 66, "enough in most people,", INK)
text(518, 82, "and none is a verdict.", INK)
# numbers
P, q, OR = 0.01, 0.30, 12
lo, hi = 0.0, P
for _ in range(60):
    p0 = (lo + hi) / 2
    odds = OR * p0 / (1 - p0)
    p1 = odds / (1 + odds)
    if q * p1 + (1 - q) * p0 > P:
        hi = p0
    else:
        lo = p0
n1, n0 = round(1000 * p1), round(1000 * p0)
text(8, 252, "Strong risk factor, small risk: coeliac disease and HLA type (each dot: 2 of 1000 people)", INK, "start", True, 12)
for x, n, c, s in ((8, n1, RED, "with the risk HLA type"), (350, n0, BLUE, "without it")):
    k = round(n / 2)
    dots = [(x + 6 + 6 * (i % 50), 268 + 10 * (i // 50)) for i in range(500)]
    for part, w, col in ((dots[:k], 6, c), (dots[k:], 2, INK)):
        o.append(f'<path d="{"".join(f"M{a} {b}h0" for a, b in part)}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
    text(x, 388, f"1000 people {s}:", c, "start", True, 12)
    text(x, 404, f"about {n} develop the disease, {1000 - n} do not", c)
text(8, 428, f"Assumed: 1 % of all people affected, 30 % carry the type, odds ratio 12. Risks: {100 * p1:.1f} % against {100 * p0:.2f} %.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
