"""Backoff counters of two Wi-Fi stations over two transmissions, simulated (widths not to scale).
Used by computer-networks/network-foundations/wireless-networks."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

SLOT, DIFS, SIFS, FRAME, ACK = 24, 46, 16, 130, 44
d = Diagram(750, 235)
Y = {"A": 60, "B": 120, "receiver": 180}
X0 = 80
for n, y in Y.items():
    d.text(X0 - 12, y, n if n == "receiver" else f"station {n}", anchor="end", size=13)
cnt = {"A": 3, "B": 7}
redraw = iter([9, None])
x = X0
rounds = 0
while rounds < 2:
    d.line([(x, 34), (x, 205)], color=GREY, lw=1, dash="3 4")
    for n in cnt:
        d.box(x, Y[n] - 14, DIFS, 28, "DIFS", size=12, fill=PALE["grey"], stroke=GREY)
    x += DIFS
    k = min(cnt.values())
    for i in range(k):
        for n in cnt:
            d.box(x, Y[n] - 14, SLOT, 28, cnt[n] - i, size=12)
        x += SLOT
    win = min(cnt, key=cnt.get)
    other = "B" if win == "A" else "A"
    cnt = {n: c - k for n, c in cnt.items()}
    d.box(x, Y[win] - 14, FRAME, 28, f"frame from {win}", size=13, fill=PALE["blue"])
    d.box(x, Y[other] - 14, FRAME + SIFS + ACK, 28, f"frozen at {cnt[other]}", size=13, dash="4 3", stroke=GREY)
    x += FRAME + SIFS
    d.box(x, Y["receiver"] - 14, ACK, 28, "ACK", size=12, fill=PALE["green"])
    d.text(x - 6, Y["receiver"] + 26, "SIFS before ACK", size=12)
    x += ACK
    cnt[win] = next(redraw)
    rounds += 1
d.line([(X0, 34), (X0, 205)], color=GREY, lw=1, dash="3 4")
d.line([(X0, 222), (x, 222)], arrow=True); d.text(X0 - 12, 222, "time", anchor="end", size=13)
d.save(__file__)
