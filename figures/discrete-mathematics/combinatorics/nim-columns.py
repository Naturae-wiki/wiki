"""Nim piles 3, 4, 5 in binary with column parities, before and after the winning move.
Used by discrete-mathematics/combinatorics/combinatorial-games-and-nim."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(720, 270)


def table(x, piles, title, changed=None):
    d.text(x + 150, 22, title, bold=True)
    s = 0
    for h, name in enumerate(("fours", "twos", "units")):
        d.text(x + 150 + 48 * h, 54, name, size=12)
    for r, n in enumerate(piles):
        y = 72 + 38 * r
        s ^= n
        d.text(x + 112, y + 16, f"pile of {n}", anchor="end", bold=r == changed)
        d.cells(x + 126, y, format(n, "03b"), w=48,
                fills={i: PALE["ochre"] for i, b in enumerate(format(n, "03b")) if b == "1"})
    y = 72 + 38 * 3 + 12
    d.text(x + 112, y + 16, "nim-sum", anchor="end")
    d.cells(x + 126, y, format(s, "03b"), w=48, bold=True,
            fills={i: PALE["red"] for i, b in enumerate(format(s, "03b")) if b == "1"})
    d.text(x + 198, y + 50, f"{s}: the player to move {'can win' if s else 'loses'}", size=13)
    return s


piles = [3, 4, 5]
s = table(10, piles, "before the move")
i = next(k for k, n in enumerate(piles) if n ^ s < n)
d.line([(310, 88), (400, 88)], arrow=True)
d.text(355, 72, f"take {piles[i] - (piles[i] ^ s)}", size=13)
piles[i] ^= s
table(400, piles, "after the move", changed=i)
d.save(__file__)
