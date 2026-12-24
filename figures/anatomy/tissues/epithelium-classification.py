"""Eight covering epithelia, drawn schematically on a basement membrane.

Columns differ in cell shape or surface; the point is where the nuclei lie and which cells
reach the basement membrane. Not to scale.
Used by content/anatomy/tissues/epithelial-tissue.md.
Run: python figures/anatomy/tissues/epithelium-classification.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
PINK, LIV = "#f3e3dc", "#e3ebf1"
PW, X0 = 150, 14                      # panel width and first panel's left edge
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 352" width="680" height="352" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


cells, nuclei = [], []                # drawn last, in two groups that share their style


def cell(x, y, w, h, nx=None, ny=None, nrx=4, nry=4, fill=LIV, r=2):
    f = "" if fill == LIV else f' fill="{fill}"'
    cells.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"{f}/>')
    nuclei.append(f'<ellipse cx="{nx if nx is not None else x + w // 2}" '
                  f'cy="{ny if ny is not None else y + h // 2}" rx="{nrx}" ry="{nry}"/>')
    return ""


def panel(col, row, title, sub):
    x = X0 + col * 168
    y = 108 + row * 172               # basement membrane
    out.append(f'<path d="M{x} {y + 2}h{PW}" stroke="{RED}" stroke-width="4"/>')
    out.append(f'<text x="{x + PW // 2}" y="{y + 24}" text-anchor="middle" font-weight="bold">{title}</text>')
    out.append(f'<text x="{x + PW // 2}" y="{y + 40}" text-anchor="middle" font-size="11">{sub}</text>')
    return x, y


x, y = panel(0, 0, "Simple squamous", "one layer, flat")
for i in range(3):
    a = x + i * 50
    out.append(f'<path d="M{a} {y}v-6q13 0 17 -7q8 -5 16 0q4 7 17 7v6z" fill="{LIV}" stroke="{INK}"/>'
               f'<ellipse cx="{a + 25}" cy="{y - 8}" rx="8" ry="3" fill="{BLUE}"/>')
x, y = panel(1, 0, "Simple cuboidal", "one layer, cube-shaped")
out += [cell(x + i * 30, y - 30, 30, 30, nrx=6, nry=6) for i in range(5)]
x, y = panel(2, 0, "Simple columnar", "one layer, tall")
out += [cell(x + i * 25, y - 74, 25, 74, ny=y - 20, nrx=5, nry=9) for i in range(6)]
x, y = panel(3, 0, "Pseudostratified", "one layer, all reach base")
# tall ciliated cells between short basal cells; every cell stands on the basement membrane
out.append(f'<rect x="{x}" y="{y - 74}" width="150" height="74" fill="{LIV}" stroke="{INK}"/>')
for i in range(5):
    a = x + i * 30
    if i:
        out.append(f'<path d="M{a} {y - 74}v44" stroke="{INK}"/>')
        out.append(f'<path d="M{a - 9} {y}q0 -24 9 -30q9 6 9 30" fill="{PINK}" stroke="{INK}"/>'
                   f'<circle cx="{a}" cy="{y - 11}" r="4" fill="{BLUE}"/>')
    out.append(f'<ellipse cx="{a + 15}" cy="{y - (36 if i % 2 else 50)}" rx="5" ry="8" fill="{BLUE}"/>')
    out.append('<path d="' + "".join(f"M{a + 5 + 5 * k} {y - 74}q3 -5 0 -10" for k in range(5))
               + f'" fill="none" stroke="{INK}"/>')
out.append(f'<text x="{x + 75}" y="{y - 90}" text-anchor="middle" font-size="11">cilia</text>')


def strat(x, y, tops):
    """basal and middle layers of a stratified epithelium, then the given number of flat layers"""
    out.extend(cell(x + i * 15, y - 20, 15, 20, nrx=3, nry=5) for i in range(10))
    out.extend(cell(x + i * 25, y - 38, 25, 18, nrx=5, nry=4) for i in range(6))
    out.extend(cell(x + i * 30, y - 52, 30, 14, nrx=6, nry=3) for i in range(5))
    for k in range(tops):
        out.extend(cell(x + i * 50, y - 60 - 8 * k, 50, 8, nrx=7, nry=2) for i in range(3))


x, y = panel(0, 1, "Stratified squamous", "non-keratinised, moist")
strat(x, y, 3)
x, y = panel(1, 1, "Stratified squamous", "keratinised, dead on top")
strat(x, y, 1)
for k in range(4):
    out.append(f'<path d="' + "".join(f"M{x + (k % 2) * 12 + i * 46} {y - 63 - 6 * k}h40" for i in range(3))
               + f'" stroke="{OCHRE}" stroke-width="4"/>')
out.append(f'<text x="{x + 75}" y="{y - 90}" text-anchor="middle" font-size="11">no nuclei</text>')
x, y = panel(2, 1, "Transitional", "organ empty: rounded")
out += [cell(x + i * 15, y - 18, 15, 18, nrx=3, nry=4) for i in range(10)]
out += [cell(x + i * 25, y - 36, 25, 18, nrx=4, nry=4, r=6) for i in range(6)]
out += [cell(x + i * 25, y - 54, 25, 18, nrx=4, nry=4, r=6) for i in range(6)]
out += [f'<path d="M{x + i * 50} {y - 54}v-10q0 -16 25 -16q25 0 25 16v10z" fill="{PINK}" stroke="{INK}"/>'
        f'<circle cx="{x + i * 50 + 25}" cy="{y - 65}" r="5" fill="{BLUE}"/>' for i in range(3)]
x, y = panel(3, 1, "Transitional", "organ full: flat")
out += [cell(x + i * 25, y - 12, 25, 12, nrx=5, nry=3) for i in range(6)]
out += [cell(x + i * 30, y - 23, 30, 11, nrx=6, nry=3) for i in range(5)]
out += [cell(x + i * 75, y - 33, 75, 10, nrx=9, nry=3, fill=PINK) for i in range(2)]

out.append(f'<g fill="{LIV}" stroke="{INK}">' + "".join(cells) + f'</g><g fill="{BLUE}">' + "".join(nuclei) + '</g>')
out.append(f'<path d="M14 340h26" stroke="{RED}" stroke-width="4"/><text x="46" y="344">basement membrane</text>'
           f'<ellipse cx="222" cy="340" rx="7" ry="5" fill="{BLUE}"/><text x="236" y="344">nucleus</text>'
           f'<text x="666" y="344" text-anchor="end">free (apical) surface is at the top</text>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(s for s in out if s) + "\n", encoding="utf-8")
