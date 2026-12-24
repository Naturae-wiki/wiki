"""Simplified stack frame with a canary after inputs of 16, 20 and 40 bytes; each cell is 4 bytes.
Used by content/cryptography/system-security/memory-corruption-and-its-defences.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, GREEN, PALE

FIELDS = [("buffer", 0, 16, "blue"), ("variable", 16, 24, "grey"), ("canary", 24, 32, "ochre"), ("return address", 32, 40, "green")]
X0, W, H = 130, 50, 36
d = Diagram(800, 290)
for name, a, b, c in FIELDS:
    d.text(X0 + W * (a + b) / 8, 22, name, size=13, bold=True)
    d.text(X0 + W * (a + b) / 8, 42, f"bytes {a} to {b - 1}", size=12)
for row, n in enumerate((16, 20, 40)):
    y = 62 + row * 62
    d.text(X0 - 12, y + H / 2, f"input {n} bytes", size=13, anchor="end")
    for name, a, b, c in FIELDS:
        for k in range(a, b, 4):
            hit = k < n
            bad = hit and name != "buffer"
            d.box(X0 + W * k / 4, y, W, H, "x" if bad else ("in" if hit else ""), fill=PALE["red"] if bad else PALE[c], size=13)
        d.box(X0 + W * a / 4, y, W * (b - a) / 4, H, lw=2.5)
    canary_ok = n <= 24
    d.text(X0 + W * 10 + 12, y + 9, "canary intact" if canary_ok else "canary changed", size=13, anchor="start", color=GREEN if canary_ok else RED)
    d.text(X0 + W * 10 + 12, y + 27, "function returns" if canary_ok else "program stops", size=13, anchor="start")
d.line([(X0, 258), (X0 + 500, 258)], arrow=True)
d.text(X0 + 250, 275, "higher addresses", size=13)
d.save(__file__)
