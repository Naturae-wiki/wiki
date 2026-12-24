"""Space-time diagram of a collision on a 1000 m cable: B starts 4 us after A, delay 5 us.
Used by computer-networks/network-foundations/ethernet-and-medium-access."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

TAU, TB, END = 5.0, 4.0, 10.0                    # microseconds
XA, XB, Y0, S = 230, 530, 70, 32
d = Diagram(760, int(Y0 + S * END) + 25)
Y = lambda t: Y0 + S * t
X = lambda u: XA + (XB - XA) * u                 # u: position as a fraction of the cable


def poly(pts, fill):
    d.shapes.append('<path d="M' + " L".join(f"{X(u):.1f} {Y(t):.1f}" for u, t in pts) + f' Z" fill="{fill}"/>')


meet = (TAU + TB) / 2                            # the two fronts cross here
um = meet / TAU
poly([(0, 0), (um, meet), (0, TB + TAU)], PALE["blue"])
poly([(1, TB), (um, meet), (1, TAU)], PALE["ochre"])
poly([(um, meet), (1, TAU), (1, END), (0, END), (0, TB + TAU)], PALE["red"])
for pts, c in ((((0, 0), (1, TAU)), BLUE), (((1, TB), (0, TB + TAU)), RED)):
    (u0, t0), (u1, t1) = pts
    d.shapes.append(f'<path d="M{X(u0)} {Y(t0)} L{X(u1)} {Y(t1)}" stroke="{c}" stroke-width="2.5"/>')
for u in (0, 1):
    d.shapes.append(f'<path d="M{X(u)} {Y0 - 12} L{X(u)} {Y(END)}" stroke="{INK}" stroke-width="2"/>')
d.text(XA, 24, "station A", bold=True); d.text(XB, 24, "station B", bold=True)
d.text(XA, 44, "0 m", size=12); d.text(XB, 44, "1000 m", size=12)
d.text(XA - 14, Y(0), "0 µs: A starts", anchor="end", size=13)
d.text(XB + 14, Y(TB) - 5, f"{TB:g} µs: B hears nothing, starts", anchor="start", size=13)
d.text(XB + 14, Y(TAU) + 5, f"{TAU:g} µs: B detects collision", anchor="start", size=13)
d.text(XA - 14, Y(TB + TAU), f"{TB + TAU:g} µs: A detects collision", anchor="end", size=13)
d.text(X(.22), Y(3.6), "signal of A only", size=13)
d.text(X(.6), Y(8.2), "both signals overlap", size=13)
d.text(X(.62), Y(1.2), "cable silent", size=13)
d.save(__file__)
