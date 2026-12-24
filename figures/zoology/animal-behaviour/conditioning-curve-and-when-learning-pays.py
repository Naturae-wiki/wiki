"""Left: associative strength in acquisition and extinction (error-correction rule, rate 0.25).
Right: when learning beats a fixed response, boundary p = 1 - n/N with n = 3 errors.
Used by content/zoology/animal-behaviour/innate-and-learned-behaviour.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

A, n = 0.25, 3
V = [0.0]
for t in range(20):
    V.append(V[-1] + A * ((1 if t < 10 else 0) - V[-1]))
f = Svg(660, 330, 13)
Y = lambda v: 275 - 215 * v


def axes(x0, x1, title, xl, yl, ticks, X):
    f.text((x0 + x1) / 2, 20, title, 14, weight="bold")
    f.line(x0, 275, x1, 275); f.line(x0, 275, x0, 55)
    for t in ticks:
        f.line(X(t), 275, X(t), 280); f.text(X(t), 295, str(t))
    for v in (0, 0.5, 1):
        f.line(x0 - 5, Y(v), x0, Y(v)); f.text(x0 - 9, Y(v) + 4, str(v), anchor="end")
    f.text((x0 + x1) / 2, 317, xl); f.text(x0 - 5, 44, yl, anchor="start")


X = lambda t: 50 + 12 * t
axes(50, 295, "Conditioning and extinction", "trials", "associative strength V", (0, 5, 10, 15, 20), X)
f.line(X(10), 275, X(10), 60, INK, 1.2, "4 4")
f.path([(X(i), Y(v)) for i, v in enumerate(V)], BLUE, 2)
for i, v in enumerate(V):
    f.circle(X(i), Y(v), 3, fill=BLUE if i <= 10 else "#fbf8f2", stroke=BLUE)
f.text(X(7.2), 215, "bell + food"); f.text(X(15.8), 110, "bell alone")
X = lambda N: 385 + 6.25 * N
axes(385, 635, "When does learning pay?", "times the situation is met, N", "chance p that the fixed response is right",
     (0, 10, 20, 30, 40), X)
f.path([(X(3 + 37 * i / 70), Y(1 - n / (3 + 37 * i / 70))) for i in range(71)], RED, 2.4)
f.text(X(3) + 6, 80, "fixed", anchor="start", weight="bold")
f.text(X(26), 190, "learning does better", weight="bold")
for N, p in ((5, 0.7), (30, 0.7)):
    f.circle(X(N), Y(p), 4.5, fill=INK)
f.text(X(5) + 1, Y(.7) - 9, "A"); f.text(X(30) + 13, Y(.7) + 5, "B")
f.save(__file__)
if __name__ == "__main__":
    print(V[1], V[2], V[5], V[10], V[15], V[20])
