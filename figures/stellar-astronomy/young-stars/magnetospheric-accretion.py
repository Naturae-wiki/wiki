"""Side view of magnetospheric accretion onto a T Tauri star: the dipole field truncates the
disc at about 6 stellar radii (the page's worked example), gas climbs along the field lines and
falls onto hot spots at high latitude. Used by content/stellar-astronomy/young-stars/t-tauri-stars.md."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(720, 360)
cx, cy, Rs = 120, 180, 34          # star centre and radius in px
rT = 5.9                           # truncation radius in stellar radii
s = Rs                             # px per stellar radius

# dipole field lines r = L sin^2(theta), drawn on both hemispheres, right side only
for L, col, lw in ((rT, RED, 2.2), (3.5, GREY, 1.2), (8.5, GREY, 1.2)):
    pts = []
    for i in range(0, 181):
        th = math.radians(i)
        r = L * math.sin(th) ** 2
        if r < 1:
            continue
        pts.append((cx + r * math.sin(th) * s, cy - r * math.cos(th) * s))
    # split into the two halves that leave the star
    up = [p for p in pts if p[1] <= cy]; dn = [p for p in pts if p[1] >= cy]
    d.line(up, color=col, lw=lw); d.line(dn, color=col, lw=lw)
# disc from truncation radius outwards
x0 = cx + rT * s
d.shapes.append(f'<path d="M{x0} {cy} L700 {cy-18} L700 {cy+18} Z" fill="{PALE["ochre"]}" stroke="{OCHRE}" stroke-width="1.5"/>')
d.node(cx, cy, "", r=Rs, fill=PALE["ochre"], stroke=INK)
# hot spots where the red line meets the star: sin^2(th) = 1/rT
th = math.asin(math.sqrt(1 / rT))
for sg in (1, -1):
    hx, hy = cx + s * math.sin(th), cy - sg * s * math.cos(th)
    d.node(hx, hy, "", r=6, fill=RED, stroke=INK, lw=1)
d.text(cx, cy, "star", size=13)
d.text(cx + 85, 40, "hot spot (shock)", size=13, anchor="start")
d.line([(cx + 82, 46), (cx + s * math.sin(th) + 6, cy - s * math.cos(th) - 4)], color=INK, lw=1)
d.text(cx + 5.0 * s, cy - 1.1 * s, "accretion column", size=13, color=RED)
d.text(560, cy - 40, "disc", size=14)
d.line([(cx, cy + 112), (x0, cy + 112)], color=INK, lw=1, arrow=True)
d.text((cx + x0) / 2, cy + 128, "truncation radius, about 6 stellar radii", size=13)
d.line([(x0, cy + 6), (x0, cy + 104)], color=INK, lw=1, dash="3 3")
d.text(400, cy + 112, "closed field lines", size=13, color=GREY, anchor="start")
d.save(__file__)
