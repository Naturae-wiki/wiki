"""A burst of eight packets through a token bucket (1 token per ms, depth 4) used as shaper and as policer;
departures are computed. Used by computer-networks/internet-protocols/quality-of-service."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, PALE

RATE, DEPTH = 1, 4
ARRIVE = [2] * 8 + [12]

level, last, out, curve = DEPTH, 0, [], [(0, DEPTH)]
for t in ARRIVE:  # shaper: wait for a whole token
    now = max(t, last)
    level_now = min(DEPTH, level + RATE * (now - last))
    if level + RATE * (now - last) > DEPTH and level < DEPTH:
        curve.append((last + (DEPTH - level) / RATE, DEPTH))
    if level_now < 1:
        now += (1 - level_now) / RATE
        level_now = 1
    curve += [(now, level_now), (now, level_now - 1)]
    level, last = level_now - 1, now
    out.append(now)
curve.append((13, min(DEPTH, level + RATE * (13 - last))))

plevel, plast, passed, dropped = DEPTH, 0, [], []
for t in ARRIVE:  # policer: no waiting
    plevel, plast = min(DEPTH, plevel + RATE * (t - plast)), t
    if plevel >= 1:
        plevel -= 1
        passed.append(t)
    else:
        dropped.append(t)
print(out, passed, dropped)

d = Diagram(740, 480)
X, U = 130, 44


def row(base, name, times, extra=()):
    d.text(X - 14, base - 10, name, bold=True, anchor="end")
    d.line([(X, base), (X + 13 * U, base)])
    seen = {}
    for t, bad in [(t, False) for t in times] + [(t, True) for t in extra]:
        k = seen[t] = seen.get(t, -1) + 1
        d.box(X + t * U - 12, base - 13 * (k + 1), 24, 13, "×" if bad else "", size=13,
              fill="#ffffff" if bad else PALE["blue"], stroke=RED if bad else INK, color=RED if bad else INK)


row(120, "Arrivals", ARRIVE)
row(200, "Shaper", out)
row(320, "Policer", passed, dropped)
d.text(X + 2 * U + 24, 235, "× dropped", size=13, color=RED, anchor="start")
base, V = 440, 20
d.text(X - 28, base - 48, "Tokens", bold=True, anchor="end")
d.text(X - 28, base - 30, "(shaper)", size=13, anchor="end")
d.line([(X, base - 90), (X, base), (X + 13 * U, base)])
for v in (0, 2, 4):
    d.text(X - 8, base - v * V, v, size=12, anchor="end")
for t in range(0, 14, 2):
    d.line([(X + t * U, base), (X + t * U, base + 5)])
    d.text(X + t * U, base + 16, t, size=12)
d.text(X + 13 * U, base + 16, "ms", size=12)
d.line([(X + t * U, base - v * V) for t, v in curve], color=BLUE, lw=2.5)
d.save(__file__)
