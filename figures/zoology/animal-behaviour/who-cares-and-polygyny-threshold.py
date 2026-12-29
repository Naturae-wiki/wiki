"""Left: which pattern of care is stable, in the plane (male's gain f_m, female's gain f_f from deserting), for a
brood of 6 with survival 0.05, 0.40, 0.60 with zero, one, two carers. Right: polygyny threshold, young of a female
against territory quality q, sole mate 6q/(q+2) and second mate 70% of that.

Used by content/zoology/animal-behaviour/mating-systems-and-parental-care.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

N, S0, S1, S2 = 6, 0.05, 0.40, 0.60
A, B = N * (S2 - S1), N * (S1 - S0)        # value of the second carer, of the first carer
f1 = lambda q: 6 * q / (q + 2)
f2 = lambda q: 0.7 * f1(q)
Q0 = 1.0
QT = 2 * (f1(Q0) / 0.7) / (6 - f1(Q0) / 0.7)   # f2(QT) = f1(Q0)

if __name__ == "__main__":
    print(A, B, QT)
    fig = Svg(660, 350)
    fig.text(175, 22, "Which care is stable?", 15, weight="bold")
    X, Y = (lambda m: 50 + 82 * m), (lambda f: 295 - 82 * f)
    T = 3.0
    for x1, y1, x2, y2, col in ((0, 0, A, A, "#dfe8d3"), (A, 0, T, A, "#f1dcd6"), (B, A, T, B, "#f1dcd6"),
                                (0, A, A, T, "#d7e3ec"), (A, B, B, T, "#d7e3ec"), (A, A, B, B, "#f0e2c6")):
        fig.rect(X(x1), Y(y2), X(x2) - X(x1), Y(y1) - Y(y2), fill=col, stroke="none")
    for p in ([(A, 0), (A, T)], [(0, A), (T, A)], [(B, A), (B, T)], [(A, B), (T, B)]):
        fig.path([(X(a), Y(b)) for a, b in p], INK, 1.2)
    fig.line(X(0), Y(0), X(T), Y(0), INK, 1.4)
    fig.line(X(0), Y(0), X(0), Y(T), INK, 1.4)
    for t in range(4):
        fig.line(X(t), Y(0), X(t), Y(0) + 5, INK, 1.2)
        fig.text(X(t), Y(0) + 20, str(t), 13)
        fig.line(X(0) - 5, Y(t), X(0), Y(t), INK, 1.2)
        fig.text(X(0) - 9, Y(t) + 5, str(t), 13, anchor="end")
    fig.text(X(A / 2), Y(A / 2) + 5, "both", 14, GREEN)
    fig.text(X((A + T) / 2), Y(A / 2) + 5, "female only", 14, RED)
    fig.text(X(A / 2), Y((A + T) / 2) + 5, "male only", 14, BLUE)
    fig.text(X((A + B) / 2), Y((A + B) / 2) - 4, "one of", 13)
    fig.text(X((A + B) / 2), Y((A + B) / 2) + 13, "the two", 13)
    fig.text(X((B + T) / 2), Y((B + T) / 2) + 5, "neither", 14)
    fig.text(175, 340, "male's gain from deserting (young)", 13)
    fig.raw('<text transform="translate(14 172) rotate(-90)" font-size="13" fill="#2b2724" '
            'text-anchor="middle">female\'s gain from deserting (young)</text>')

    fig.text(515, 22, "Sole mate or second mate?", 15, weight="bold")
    X, Y = (lambda q: 390 + 62 * q), (lambda w: 295 - 57 * w)
    fig.line(X(0), Y(0), X(4), Y(0), INK, 1.4)
    fig.line(X(0), Y(0), X(0), Y(4.2), INK, 1.4)
    for t in range(5):
        fig.line(X(t), Y(0), X(t), Y(0) + 5, INK, 1.2)
        fig.text(X(t), Y(0) + 20, str(t), 13)
        fig.line(X(0) - 5, Y(t), X(0), Y(t), INK, 1.2)
        fig.text(X(0) - 9, Y(t) + 5, str(t), 13, anchor="end")
    qs = [i / 15 for i in range(61)]
    fig.path([(X(q), Y(f1(q))) for q in qs], GREEN, 2.4)
    fig.path([(X(q), Y(f2(q))) for q in qs], RED, 2.4, "7 4")
    fig.line(X(0), Y(2), X(QT), Y(2), INK, 1.1, "2 4")
    fig.line(X(Q0), Y(2), X(Q0), Y(0), INK, 1.1, "2 4")
    fig.line(X(QT), Y(2), X(QT), Y(0), INK, 1.1, "2 4")
    fig.circle(X(Q0), Y(2), 4.5, fill=GREEN, stroke=GREEN)
    fig.circle(X(QT), Y(2), 4.5, fill=RED, stroke=RED)
    fig.arrow(X(Q0), Y(0.5), X(QT), Y(0.5), INK, both=True)
    fig.text(X(QT) + 8, Y(0.5) + 5, "threshold 0.82", 13, INK, "start")
    fig.text(X(2.1), Y(3.65), "sole mate", 14, GREEN, "end")
    fig.text(X(2.75), Y(1.9), "second mate", 14, RED, "start")
    fig.text(515, 340, "quality of the territory q", 13)
    fig.text(X(0) + 8, Y(4.2) + 4, "young raised by a female", 13, INK, "start")
    fig.save(__file__)
