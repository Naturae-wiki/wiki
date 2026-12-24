"""A de novo mutation in a sequenced trio, and the Poisson spread of the number per child.

Left: genotypes of a trio at one site (schematic). Right: Poisson probabilities for the mean
2 * 1.2e-8 * 3.1e9 = 74.4 new substitutions. Used by genetics/mutation-and-repair/mutation-rate.
"""
import sys
from math import exp, lgamma, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

M = 2 * 1.2e-8 * 3.1e9
fig = Svg(660, 310, font=13)
fig.text(140, 24, "One site in a sequenced trio", 14, weight="bold")
fig.rect(35, 50, 70, 46)
fig.circle(210, 73, 25)
fig.line(105, 73, 185, 73)
fig.line(145, 73, 145, 150)
fig.path([(145, 150), (180, 185), (145, 220), (110, 185)], close=True, color=RED)
for x, y, s in ((70, 78, "C/C"), (210, 78, "C/C"), (145, 190, "C/T")):
    fig.text(x, y, s, 14, weight="bold")
fig.text(70, 116, "father")
fig.text(210, 116, "mother")
fig.text(190, 190, "child", anchor="start")
fig.text(145, 250, "T is in about half the child's reads")
fig.text(145, 270, "and in neither parent: a new mutation")

X = lambda k: 330 + (k - 40) * 4.3
Y = lambda p: 245 - p * 3800
P = lambda k: exp(k * log(M) - M - lgamma(k + 1))
fig.text(480, 24, "New substitutions per child", 14, weight="bold")
for k in range(44, 107):
    fig.line(X(k), 245, X(k), Y(P(k)), BLUE, 2.6)
fig.line(326, 245, 635, 245)
for k in range(40, 111, 10):
    fig.line(X(k), 245, X(k), 250)
    fig.text(X(k), 266, str(k))
fig.line(326, 245, 326, 50)
for p in (0.01, 0.02, 0.03, 0.04, 0.05):
    fig.line(321, Y(p), 326, Y(p))
    fig.text(317, Y(p) + 5, f"{p:.2f}", anchor="end")
fig.line(X(M), 245, X(M), 58, RED, 1.6, "5 4")
fig.text(X(M) + 6, 64, "mean 74.4", color=RED, anchor="start")
fig.text(480, 290, "number of new mutations")
fig.text(330, 44, "probability", anchor="start")
fig.save(__file__)
