"""Strike, dip and apparent dip for the page 'Strike, dip and plunge'
(geology/structural-geology/orientation-of-planes-and-lines). Left: map view of a bed striking
030 and dipping 40 degrees to the south-east, with the map symbol and a section line at 30 degrees
to strike. Right: the true dip in a vertical section perpendicular to strike and the smaller
apparent dip, computed from tan(apparent) = tan(dip) sin(angle to strike), in the oblique section."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(760, 380)
# map view
cx, cy, L = 190, 200, 130
d.box(40, 50, 300, 300, fill="none", stroke=GREY)
d.line([(cx, 70), (cx, 40)], arrow=True); d.text(cx + 14, 46, "N", bold=True)
strike = math.radians(30)
sx, sy = math.sin(strike), -math.cos(strike)
d.line([(cx - L * sx, cy - L * sy), (cx + L * sx, cy + L * sy)], color=INK, lw=3)
d.text(cx + L * sx + 4, cy + L * sy - 14, "strike 030", size=13, anchor="start")
dd = math.radians(120)
d.line([(cx, cy), (cx + 30 * math.sin(dd), cy - 30 * math.cos(dd))], color=INK, lw=3)
d.text(cx + 44 * math.sin(dd) + 4, cy - 44 * math.cos(dd) + 2, "40", size=14, bold=True, anchor="start")
d.line([(cx, cy), (cx + 115 * math.sin(dd), cy - 115 * math.cos(dd))], color=RED, dash="6 4", arrow=True)
d.text(cx + 120 * math.sin(dd) - 8, cy - 120 * math.cos(dd) + 22, "dip direction 120", size=13, color=RED, anchor="middle")
sec = math.radians(60)
d.line([(cx, cy), (cx + 125 * math.sin(sec), cy - 125 * math.cos(sec))], color=BLUE, dash="2 3", arrow=True)
d.text(cx + 128 * math.sin(sec) - 5, cy - 128 * math.cos(sec) - 16, "section 060", size=13, color=BLUE)
d.text(190, 368, "map view", size=13, color=GREY)
# sections
def section(x0, y0, w, ang, label, color):
    a = math.radians(ang)
    d.line([(x0, y0), (x0 + w + 60, y0)], color=GREY)
    d.line([(x0, y0), (x0 + w, y0 + w * math.tan(a))], color=color, lw=2.5)
    r = 50
    pts = [(x0 + r * math.cos(t), y0 + r * math.sin(t)) for t in [i * a / 12 for i in range(13)]]
    d.line(pts, color=color)
    d.text(x0 + r + 34, y0 + 16, f"{ang:.1f}°", size=13, color=color, anchor="start")
    d.text(x0 + w / 2, y0 - 16, label, size=13, color=color)
section(440, 80, 170, 40, "section perpendicular to strike: true dip", RED)
app = math.degrees(math.atan(math.tan(math.radians(40)) * math.sin(math.radians(30))))
section(440, 262, 170, app, "section at 30° to strike: apparent dip", BLUE)
d.save(__file__)
