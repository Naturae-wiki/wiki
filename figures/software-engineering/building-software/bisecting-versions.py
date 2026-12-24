"""Bisection over versions 0..16 with the fault introduced by change 11, computed step by step.
Used by software-engineering/building-software/debugging."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, GREEN, PALE

N, CULPRIT, W = 16, 11, 32
d = Diagram(760, 285)
x0 = 90
d.text(20, 26, "version", size=13, anchor="start")
for v in range(N + 1):
    d.text(x0 + v * W + W / 2, 26, v, size=13)
lo, hi, k = 0, N, 0
while True:
    y = 46 + 46 * k
    row = [""] * (N + 1)
    row[lo], row[hi] = "G", "B"
    fills = {v: PALE["ochre"] for v in range(lo + 1, hi + 1)}
    done = hi - lo == 1
    mid = (lo + hi) // 2
    if not done:
        row[mid] = "?"
    d.cells(x0, y, row, w=W, h=28, fills=fills, bold=True)
    d.text(20, y + 14, "result" if done else f"test {k + 1}", size=13, anchor="start")
    if done:
        d.text(x0 + (N + 1) * W + 10, y + 14, f"change {hi}", anchor="start", bold=True, color=RED)
        break
    bad = mid >= CULPRIT
    d.text(x0 + (N + 1) * W + 10, y + 14, f"{mid} is " + ("bad" if bad else "good"), anchor="start",
           color=RED if bad else GREEN)
    lo, hi = (lo, mid) if bad else (mid, hi)
    k += 1
d.text(x0, 270, "G: known good;  B: known bad;  ?: tested now;  shaded: possible culprit", size=13, anchor="start")
d.save(__file__)
