"""Four dopamine pathways with the effect of D2 blockade in each, and D2 occupancy against drug
concentration with the published odds ratios for movement side effects.
Used by content/pharmacology/central-nervous-system-drugs/antipsychotic-drug-classes.md.
Writes a small hand-built SVG next to this script.
Run: python figures/pharmacology/central-nervous-system-drugs/dopamine-pathways-occupancy.py"""
from math import atan2, cos, sin
from pathlib import Path

W, H = 700, 430
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle", c=INK):
    text(x, y, s, anchor, c, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def poly(pts, c, w=2.2, dash=""):
    d = "M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts)
    path(d, c, w, "none", f' stroke-dasharray="{dash}"' if dash else "")


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


title(165, 24, "One receptor, four pathways")
rows = [("mesolimbic", "ventral midbrain → limbic areas", "psychotic symptoms ease", GREEN),
        ("mesocortical", "ventral midbrain → frontal cortex", "role less certain", OCHRE),
        ("nigrostriatal", "substantia nigra → striatum", "movement disorders", RED),
        ("tuberoinfundibular", "hypothalamus → pituitary", "prolactin rises", BLUE)]
y = 42
for n, r, e, c in rows:
    o.append(f'<rect x="15" y="{y}" width="300" height="76" rx="6" fill="white" stroke="{c}" stroke-width="2"/>')
    text(27, y + 20, n, "start", c, ' font-weight="bold"')
    text(27, y + 40, r)
    text(27, y + 62, "D2 blocked: " + e)
    y += 88
X0, X1, Y0, Y1 = 385, 675, 350, 70
CM = 12


def px(c):
    return round(X0 + c / CM * (X1 - X0))


def py(t):
    return round(Y0 - t * (Y0 - Y1))


title(530, 24, "Occupancy and movement side effects")
a, b = 0.65, 0.80
o.append(f'<rect x="{X0}" y="{py(b)}" width="{X1 - X0}" height="{py(a) - py(b)}" fill="#e6ecdf"/>')
path(f"M{X0} {Y1 - 8}V{Y0}H{X1}", INK, 1.2)
for c in range(0, CM + 1, 2):
    path(f"M{px(c)} {Y0}v5", INK, 1)
    text(px(c), Y0 + 19, str(c), "middle")
for t in (0, 0.2, 0.4, 0.6, 0.8, 1):
    path(f"M{X0 - 5} {py(t)}h5", INK, 1)
    text(X0 - 9, py(t) + 4, f"{round(100 * t)} %", "end")
text(530, Y0 + 40, "drug concentration / Kd", "middle")
text(X0 - 40, 48, "D2 receptors occupied")
poly([(X0 + c / 10 / CM * (X1 - X0), Y0 - (c / 10) / (1 + c / 10) * (Y0 - Y1)) for c in range(0, 121, 2)], INK)
for t, r, dx, dy in ((0.6, "1.22", 12, 16), (0.8, "1.73", 10, 20), (0.9, "2.96", 4, 24)):
    c = t / (1 - t)
    o.append(f'<circle cx="{px(c)}" cy="{py(t)}" r="5" fill="{RED}"/>')
    text(px(c) + dx, py(t) + dy, r, "start", RED, ' font-weight="bold"')
text(480, 250, "red: odds ratio of movement", "start", RED)
text(480, 265, "side effects against 0 % occupied", "start", RED)
text(480, 295, "shaded: 65 to 80 % occupied", "start", GREEN)

save()
