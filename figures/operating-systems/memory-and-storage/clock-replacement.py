"""Three states of the clock algorithm with four frames: before a fault, after it, and after a second
fault, computed by the algorithm. Used by operating-systems/memory-and-storage/page-replacement-algorithms."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, RED, PALE

frames, bits, hand = list("ABCD"), [1, 1, 0, 1], 0


def fault(page):
    global hand
    while bits[hand]:
        bits[hand] = 0
        hand = (hand + 1) % 4
    slot = hand
    frames[slot], bits[slot] = page, 1
    hand = (hand + 1) % 4
    return slot


d = Diagram(720, 290)


def draw(cx, title, new=None):
    cy, R = 155, 82
    d.text(cx, 22, title, bold=True)
    for i in range(4):
        a = math.radians(-90 + 90 * i)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        d.box(x - 27, y - 21, 54, 42, f"{frames[i]}\nbit {bits[i]}", size=13,
              fill=PALE["ochre"] if i == new else "#ffffff", lw=2.5 if i == new else 1.5)
    a = math.radians(-90 + 90 * hand)
    d.node(cx, cy, r=4, fill=RED, stroke=RED)
    d.line([(cx, cy), (cx + 50 * math.cos(a), cy + 50 * math.sin(a))], color=RED, lw=2.5, arrow=True)


draw(120, "before")
s = fault("E")
draw(360, "fault on E: C evicted", s)
bits[1] = 1
s = fault("F")
draw(600, "B used, then fault on F", s)
assert frames == list("FBED") and bits == [1, 1, 1, 0]
d.save(__file__)
