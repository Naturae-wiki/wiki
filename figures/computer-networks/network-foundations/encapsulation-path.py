"""Headers added by a host, handled by a router and removed by a server; widths and sizes computed.
Used by computer-networks/network-foundations/network-layers."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

DATA, TCP, IP, EH, ET = 100, 20, 20, 14, 4
C = {"HTTP": "#ffffff", "TCP": PALE["green"], "IP": PALE["ochre"], "Eth": PALE["blue"], "Eth2": PALE["red"]}
WID = {"HTTP": 62, "TCP": 36, "IP": 30, "Eth": 34, "T": 16}
d = Diagram(800, 330)
ROW = {"application": 70, "transport": 125, "network": 180, "link": 235}
for name, y in ROW.items():
    d.text(12, y, name, anchor="start", size=13, italic=True)


def unit(cx, y, level, eth="Eth"):
    """Unit of a layer: level 0 application ... 3 link."""
    parts = [("HTTP", "HTTP")]
    size = DATA
    if level >= 1: parts.insert(0, ("TCP", "TCP")); size += TCP
    if level >= 2: parts.insert(0, ("IP", "IP")); size += IP
    if level >= 3: parts.insert(0, (eth, "Eth")); parts.append((eth, "T")); size += EH + ET
    w = sum(WID[k] for _, k in parts)
    x = cx - w / 2
    for col, k in parts:
        d.box(x, y - 13, WID[k], 26, {"T": ""}.get(k, k), fill=C[col], size=12)
        x += WID[k]
    d.text(cx, y + 22, f"{size} bytes", size=12)


for cx, name, lo in ((190, "host", 0), (425, "router", 2), (680, "server", 0)):
    top = 45 if lo == 0 else 155
    d.box(cx - 100, top, 200, 270 - top, r=6)
    d.text(cx, top - 16, name, bold=True)
for l, y in enumerate(ROW.values()):
    unit(190, y, l); unit(680, y, l, "Eth2")
unit(425, ROW["network"], 2)
# the router holds the old frame on its left and the new one on its right
d.box(335, ROW["link"] - 13, 84, 26, "old frame", fill=C["Eth"], size=12)
d.box(431, ROW["link"] - 13, 84, 26, "new frame", fill=C["Eth2"], size=12)
d.line([(377, 222), (377, 196)], arrow=True); d.line([(473, 196), (473, 222)], arrow=True)
d.line([(190, 270), (190, 300), (377, 300), (377, 248)], arrow=True, color=BLUE, lw=2)
d.line([(473, 248), (473, 300), (680, 300), (680, 270)], arrow=True, color=RED, lw=2)
d.text(284, 314, "first link", size=13); d.text(578, 314, "second link", size=13)
d.save(__file__)
