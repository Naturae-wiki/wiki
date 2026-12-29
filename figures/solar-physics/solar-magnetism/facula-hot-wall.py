"""Why faculae appear near the limb: a magnetic flux sheet 200 km wide whose visible floor lies 205 km below the
normal surface, seen from straight above and at 50 degrees. Lengths to scale (0.4 pixels per km), field lines
spread as exp(z/4H) with H = 135 km. Used by active-regions-and-faculae.md."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

S, H, WIDTH, DEPTH, Y0, BOT = 0.4, 135, 200, 205, 200, 320
d = Diagram(760, 395)


def panel(cx, title, angle):
    a, b, floor = cx - WIDTH * S / 2, cx + WIDTH * S / 2, Y0 + DEPTH * S
    left, right = cx - 170, cx + 170
    d.lines.append(f'<path d="M{left} {Y0} L{a} {Y0} L{a} {floor} L{b} {floor} L{b} {Y0} L{right} {Y0} '
                   f'L{right} {BOT} L{left} {BOT} Z" fill="{PALE["ochre"]}"/>')
    d.line([(left, Y0), (a, Y0), (a, floor), (b, floor), (b, Y0), (right, Y0)], lw=2.5)
    for s in (-1, 1):
        pts = [(cx + s * WIDTH * S / 2 * math.exp((Y0 - y) / S / (4 * H)), y) for y in range(BOT, 95, -15)]
        d.line(pts, color=BLUE, lw=1.6)
    d.text(cx, 24, title, size=15, bold=True)
    t = math.radians(angle)
    if angle:
        reach = min(DEPTH, WIDTH / math.tan(t)) * S          # part of the wall that can be seen
        d.line([(b, Y0), (b, Y0 + reach)], color=RED, lw=7)
        starts = [(b - 3, Y0 + reach * q) for q in (0.12, 0.5, 0.88)]
    else:
        starts = [(cx + k * WIDTH * S, floor) for k in (-0.25, 0, 0.25)]
    for x, y in starts:
        n = 225 if angle else 205
        d.line([(x, y), (x - n * math.sin(t), y - n * math.cos(t))], lw=1.6, dash="6 4", arrow=True)
    d.text(left + 6, Y0 + 22, "granule", anchor="start")
    d.text(right - 6, Y0 + 22, "granule", anchor="end")
    return left, right, a, b, floor


panel(195, "Disc centre: seen from above", 0)
l, r, a, b, f = panel(565, "Near the limb: seen at 50°", 50)
d.text(b + 12, Y0 + 58, "hot wall", color=RED, anchor="start", bold=True)
d.text(195, 338, "floor visible, walls edge-on")
d.text(565, 338, "far wall faces the observer")
d.text(195, 366, "solid blue: edge of the magnetic flux", size=13)
d.text(565, 366, "dashed: light towards the observer", size=13)
d.text(r, 150, "limb", anchor="end")
d.line([(r - 40, 168), (r, 168)], arrow=True)
d.save(__file__)
