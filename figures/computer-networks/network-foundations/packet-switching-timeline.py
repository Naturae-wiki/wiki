"""Space-time diagram of three packets crossing three links by store and forward, computed.
Used by computer-networks/network-foundations/packet-switching."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, PALE, GREY

LINKS, PACKETS, TX, PROP = 3, 3, 1.0, 0.5       # ms
W, X0, Y0, S = 170, 90, 60, 48
FILL = [PALE["blue"], PALE["ochre"], PALE["green"]]
total = (PACKETS + LINKS - 1) * TX + LINKS * PROP
d = Diagram(X0 + LINKS * W + 110, int(Y0 + S * (total + .6)) + 10)
Y = lambda t: Y0 + S * t
for i, name in enumerate(["host A", "router 1", "router 2", "host B"]):
    x = X0 + i * W
    d.text(x, 22, name, bold=True, size=14)
ready = [0.0] * PACKETS                          # when each packet is complete at the current node
for l in range(LINKS):
    free = 0.0
    for p in range(PACKETS):
        start = max(ready[p], free)
        free = start + TX
        xa, xb = X0 + l * W, X0 + (l + 1) * W
        q = [(xa, Y(start)), (xb, Y(start + PROP)), (xb, Y(start + PROP + TX)), (xa, Y(start + TX))]
        d.shapes.append('<path d="M' + " L".join(f"{a:.1f} {b:.1f}" for a, b in q)
                        + f' Z" fill="{FILL[p]}" stroke="{INK}"/>')
        d.text((xa + xb) / 2, Y(start + (PROP + TX) / 2), f"packet {p + 1}", size=13)
        ready[p] = start + PROP + TX
assert abs(ready[-1] - total) < 1e-9
for i in range(LINKS + 1):                       # node lines on top of the bands
    x = X0 + i * W
    d.shapes.append(f'<path d="M{x} {Y0 - 20} L{x} {Y(total + .4):.1f}" stroke="{INK}" stroke-width="2"/>')
for t in range(int(total) + 1):
    d.line([(X0 - 7, Y(t)), (X0, Y(t))])
    d.text(X0 - 13, Y(t), t, size=12, anchor="end")
d.text(40, Y(3.5), "time", size=13); d.text(40, Y(3.5) + 16, "(ms)", size=13)
xb = X0 + LINKS * W
d.text(xb + 12, Y(total), f"{total} ms:", size=13, anchor="start")
d.text(xb + 12, Y(total) + 16, "last bit", size=13, anchor="start")
d.save(__file__)
