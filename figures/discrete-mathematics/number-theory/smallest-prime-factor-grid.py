"""Grid of the numbers 2 to 100, each cell shaded by its smallest prime factor (computed).
Used by discrete-mathematics/number-theory/divisibility-and-prime-numbers."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, PALE

spf = {n: next(d for d in range(2, n + 1) if n % d == 0) for n in range(2, 101)}
fill = {2: PALE["blue"], 3: PALE["ochre"], 5: PALE["green"], 7: PALE["red"]}
W, H, X, Y = 58, 36, 16, 14
d = Diagram(612, 440)
for n in range(1, 101):
    x, y = X + (n - 1) % 10 * W, Y + (n - 1) // 10 * H
    if n == 1:
        continue
    prime = spf[n] == n
    if prime:
        d.box(x + 3, y + 3, W - 6, H - 6, n, lw=2.6, bold=True, size=15)
    else:
        d.box(x + 3, y + 3, W - 6, H - 6, fill=fill[spf[n]], lw=0.6)
        d.text(x + W / 2 - 5, y + H / 2, n, size=14)
        d.text(x + W - 11, y + 13, spf[n], size=12)
y = 396
for k, p in enumerate((2, 3, 5, 7)):
    c = sum(1 for n in spf if spf[n] == p and n != p)
    d.box(20 + k * 118, y, 18, 18, fill=fill[p], lw=0.6)
    d.text(44 + k * 118, y + 9, f"factor {p}: {c}", size=13, anchor="start")
d.box(494, y, 18, 18, lw=2.6)
d.text(520, y + 9, f"prime: {sum(spf[n] == n for n in spf)}", size=13, anchor="start")
d.save(__file__)
