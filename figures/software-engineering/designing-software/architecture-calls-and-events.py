"""Timeline of one order with synchronous calls and with an event queue, drawn from the durations.
Used by software-engineering/designing-software/software-architecture."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, PALE

ORDER, PAY, STOCK, MAIL, QUEUE = 10, 80, 30, 120, 5
d = Diagram(760, 400)
X0, S = 110, 2.5
X = lambda t: X0 + S * t


def lane(y, name, start, dur, fill):
    d.text(X0 - 10, y + 13, name, anchor="end")
    d.box(X(start), y, S * dur, 26, f"{dur} ms" if dur > 20 else "", fill=fill, size=12)
    if dur == ORDER:
        d.text(X(start + dur) + 7, y + 13, f"{dur} ms", size=12, anchor="start")
    return start + dur


def answer(t, y0, y1):
    d.line([(X(t), y0), (X(t), y1)], color=RED, lw=2, dash="5 3")


d.text(20, 16, "A. Calls in turn", bold=True, anchor="start")
t = 0
for i, (n, w, c) in enumerate([("order", ORDER, "grey"), ("payment", PAY, "blue"), ("stock", STOCK, "green"), ("mail", MAIL, "ochre")]):
    t = lane(34 + 32 * i, n, t, w, PALE[c])
answer(t, 28, 168)
d.text(X(t) - 8, 44, f"answer after {t} ms", color=RED, anchor="end", bold=True)

d.text(20, 192, "B. Payment by call, the rest by event", bold=True, anchor="start")
t = lane(210, "order", 0, ORDER, PALE["grey"])
t = lane(242, "payment", t, PAY, PALE["blue"])
t = lane(274, "queue", t, QUEUE, PALE["red"])
answer(t, 204, 366)
d.text(X(t) + 8, 220, f"answer after {t} ms", color=RED, anchor="start", bold=True)
d.text(X(t) + 8, 287, f"{QUEUE} ms to store the event", anchor="start", size=12)
lane(306, "stock", t, STOCK, PALE["green"])
lane(338, "mail", t, MAIL, PALE["ochre"])
d.text(380, 387, "time runs to the right; in B stock and mail are drawn starting at once, they may also start later", size=12)
d.save(__file__)
