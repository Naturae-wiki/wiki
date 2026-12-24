"""A packet and its reply crossing a translating router; the rewritten endpoints come from the table.
Used by computer-networks/internet-protocols/network-address-translation-and-firewalls."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, PALE

server = "198.51.100.7:443"
table = {"192.168.1.10:50000": "203.0.113.5:50000", "192.168.1.11:50000": "203.0.113.5:50001"}
inside = "192.168.1.11:50000"
back = {v: k for k, v in table.items()}
out1, out2 = (inside, server), (table[inside], server)
in1, in2 = (server, table[inside]), (server, back[table[inside]])
d = Diagram(800, 300)
d.box(10, 60, 90, 180, "laptop\n.1.11", fill=PALE["green"])
d.box(350, 60, 100, 180, "router\nwith table", fill=PALE["ochre"])
d.box(700, 60, 90, 180, "server", fill=PALE["blue"])
d.text(225, 24, "home network", bold=True); d.text(575, 24, "Internet", bold=True)
def packet(x, y, p, changed, right):
    for k, s in enumerate(("from", "to")):
        hot = k == changed
        d.text(x - 105, y + k * 20, f"{s:<4} {p[k]}", size=13, anchor="start", mono=True, bold=hot, color=RED if hot else INK)
    a, b = (x - 120, x + 120)
    d.line([(a, y + 40), (b, y + 40)] if right else [(b, y + 40), (a, y + 40)], arrow=True)
packet(225, 75, out1, None, True); packet(575, 75, out2, 0, True)
packet(575, 170, in1, None, False); packet(225, 170, in2, 1, False)
d.text(400, 275, "Bold: the endpoint that the router has just rewritten.", size=13)
d.save(__file__)
