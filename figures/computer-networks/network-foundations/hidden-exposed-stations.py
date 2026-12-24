"""Radio ranges in the hidden and exposed station problems; reachability is checked from the coordinates.
Used by computer-networks/network-foundations/wireless-networks."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, PALE

d = Diagram(820, 300)
R, Y = 110, 150


def rng(x, color, dash):
    d.shapes.append(f'<circle cx="{x}" cy="{Y}" r="{R}" fill="none" stroke="{color}" stroke-width="2"'
                    f' stroke-dasharray="{dash}"/>')


# hidden: A and C reach B but not each other
H = {"A": 125, "B": 210, "C": 295}
assert abs(H["A"] - H["B"]) < R < abs(H["A"] - H["C"])
rng(H["A"], BLUE, "none"); rng(H["C"], RED, "7 5")
d.edge((H["A"], Y), (H["B"], Y), arrow=True, color=BLUE, lw=2.5)
d.edge((H["C"], Y), (H["B"], Y), arrow=True, color=RED, lw=2.5)
for n, x in H.items():
    d.node(x, Y, n, fill=PALE["ochre"] if n == "B" else "#ffffff")
d.line([(210, 262), (210, Y + 20)], arrow=True)
d.text(210, 274, "collision at B", size=13)
d.text(210, 18, "hidden stations", bold=True)
d.text(80, 280, "range of A", size=13, color=BLUE); d.text(340, 280, "range of C", size=13, color=RED)
# exposed: B sends to A, C hears it
E = {"A": 485, "B": 570, "C": 655, "D": 740}
assert abs(E["B"] - E["C"]) < R < min(abs(E["C"] - E["A"]), abs(E["B"] - E["D"]))
rng(E["B"], BLUE, "none")
d.shapes.append(f'<path d="M{E["C"]} {Y - R} A{R} {R} 0 0 0 {E["C"]} {Y + R}" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="7 5"/>')
d.shapes.append(f'<path d="M{E["C"]} {Y - R} A{R} {R} 0 0 1 {E["C"]} {Y + R}" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="7 5"/>')
d.edge((E["B"], Y), (E["A"], Y), arrow=True, color=BLUE, lw=2.5)
d.edge((E["C"], Y), (E["D"], Y), arrow=True, color=RED, lw=2.5, dash="5 4")
for n, x in E.items():
    d.node(x, Y, n, fill=PALE["ochre"] if n == "C" else "#ffffff")
d.text(612, Y - 34, "C hears B", size=13)
d.text(612, 18, "exposed station", bold=True)
d.text(545, 278, "range of B", size=13, color=BLUE); d.text(680, 278, "range of C", size=13, color=RED)
d.save(__file__)
