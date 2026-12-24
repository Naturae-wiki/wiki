"""The failing call start("80x"): an exception unwinding three frames, and the same failure returned
as a value. Used by the page Exceptions and error handling."""
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(800, 340)
frames = ["int(text)", "parse_port", "load", "start"]
for x0, title, notes in (
        (20, "Exception", ["raises ValueError", "no handler: frame dropped", "finally runs: “close”", "handler runs: port = 8080"]),
        (420, "Result value", ["reports not a number", "returns Err to its caller", "closes, tests, returns Err", "tests: Err, so port = 8080"])):
    exc = x0 == 20
    d.text(x0 + 180, 20, title, size=16, bold=True)
    for i, (f, n) in enumerate(zip(frames, notes)):
        y = 45 + 72 * i
        last = i == len(frames) - 1
        d.box(x0, y, 130, 42, f, fill=PALE["green"] if last else PALE["red"] if exc and i else "#ffffff",
              dash="5 4" if exc and 0 < i < 3 else None, size=14, mono=True)
        d.text(x0 + 172, y + 21, n, size=13, anchor="start")
        if not exc and not last:
            d.line([(x0 + 65, y + 44), (x0 + 65, y + 70)], arrow=True, color=BLUE)
            d.text(x0 + 76, y + 57, "return", size=12, color=BLUE, anchor="start")
    if exc:
        d.line([(x0 + 130, 66), (x0 + 152, 66), (x0 + 152, 282), (x0 + 133, 282)], arrow=True, color=RED, lw=2)
d.text(400, 325, "callers are drawn below the functions they called; dashed frames are abandoned without returning", size=13, color=GREY)
d.save(__file__)
