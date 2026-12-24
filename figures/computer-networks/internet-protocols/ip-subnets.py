"""Bits of 203.0.113.150/26 and the division of 203.0.113.0/24 into subnets, computed with ipaddress.
Used by computer-networks/internet-protocols/ip-addressing."""
import sys
from ipaddress import ip_interface, ip_network
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, PALE

d = Diagram(780, 400)
ifc = ip_interface("203.0.113.150/26")
bits, n = f"{int(ifc.ip):032b}", ifc.network.prefixlen
X0, W = 54, 20
xs = [X0 + i * W + (i // 8) * 12 for i in range(32)]
for i, b in enumerate(bits):
    d.box(xs[i], 50, W, 28, b, fill=PALE["blue"] if i < n else PALE["ochre"], size=14, mono=True)
for k, byte in enumerate(str(ifc.ip).split(".")):
    d.text(xs[8 * k] + 4 * W, 34, byte, size=14)
for a, b, s in ((0, n - 1, f"prefix, {n} bits"), (n, 31, f"host, {32 - n} bits")):
    d.line([(xs[a] + 2, 86), (xs[a] + 2, 93), (xs[b] + W - 2, 93), (xs[b] + W - 2, 86)])
    d.text((xs[a] + xs[b] + W) / 2, 108, s, size=13)

LEFT, SC = 60, 660 / 256
root = ip_network("203.0.113.0/24")
base = int(root.network_address)


def bar(net, y, fill, label=True):
    x = LEFT + (int(net.network_address) - base) * SC
    d.box(x, y, net.num_addresses * SC, 36, fill=fill)
    d.text(x + net.num_addresses * SC / 2, y + 18, f".{int(net.network_address) - base}/{net.prefixlen}", size=13)


d.text(LEFT, 142, "203.0.113.0/24: 256 addresses", anchor="start", size=13)
y = 156
bar(root, y, "#ffffff")
cur, leaves = root, []
for _ in range(3):
    y += 48
    low, high = cur.subnets()
    last = high.prefixlen == 27
    bar(low, y, PALE["green"]); bar(high, y, PALE["green"] if last else "#ffffff")
    leaves.append(low); cur = high
leaves.append(cur)
hosts = [100, 50, 20, 20]
for net, h in zip(leaves, hosts):
    x = LEFT + (int(net.network_address) - base) * SC
    d.text(x + net.num_addresses * SC / 2, y + 56, f"{h} hosts", size=13)
    assert net.num_addresses - 2 >= h
for v in (0, 128, 192, 224, 256):
    x = LEFT + v * SC
    d.line([(x, y + 36), (x, y + 72)], dash="3 4", lw=1)
    d.text(x, y + 82, v, size=12)
d.save(__file__)
