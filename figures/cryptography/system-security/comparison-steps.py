"""Loop iterations of an early-exit comparison and of a fixed-work one, computed by running both.
Used by content/cryptography/system-security/side-channels.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, BLUE, RED, PALE

SECRET = "7302"
def early(a, b):
    n = 0
    for x, y in zip(a, b):
        n += 1
        if x != y: break
    return n
def fixed(a, b):
    n = diff = 0
    for x, y in zip(a, b):
        n += 1; diff |= ord(x) ^ ord(y)
    return n
d = Diagram(700, 290)
d.text(20, 20, f"secret {SECRET}", anchor="start", bold=True)
d.text(280, 20, "early exit", bold=True); d.text(550, 20, "fixed work", bold=True)
for i, g in enumerate(("1111", "7111", "7311", "7301", "7302")):
    y = 42 + i * 48
    d.text(20, y + 16, f"guess {g}", anchor="start", mono=True)
    for x0, f, c in ((180, early, "red"), (450, fixed, "blue")):
        n = f(SECRET, g)
        for k in range(4):
            d.box(x0 + k * 40, y, 40, 32, str(k + 1) if k < n else "", fill=PALE[c] if k < n else "none", dash=None if k < n else "3 3", size=13)
        d.text(x0 + 172, y + 16, f"{n}", size=14, anchor="start", bold=True)
d.save(__file__)
