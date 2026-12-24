"""Equilibrium constants from partition functions, from the bond length and wavenumber of H2 only.
Left: H2 = 2H, decimal logarithm of K and of its two factors against T. Right: H2 + D2 = 2HD against T,
with the limit 4. Rigid rotor, harmonic oscillator, classical rotation.

Used by content/physical-chemistry/quantum-chemistry/equilibrium-constants-from-partition-functions.md
"""
import sys
from math import exp, log, log10, pi, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

H, C, KB, U, R = 6.62607015e-34, 2.99792458e10, 1.380649e-23, 1.66053907e-27, 8.314462618
MH, MD, RE, WE, D0 = 1.007825, 2.014102, 0.0741e-9, 4401.0, 432.2e3


def mol(a, b):
    """mass, rotational temperature, vibrational temperature, symmetry number"""
    mu = a * b / (a + b)
    B = H / (8 * pi ** 2 * C * mu * U * RE ** 2)
    return (a + b) * U, H * C * B / KB, H * C * WE * sqrt(MH / 2 / mu) / KB, 2 if a == b else 1


def qtr(m, T):
    return (2 * pi * m * KB * T / H ** 2) ** 1.5 * KB * T / 1e5


def q(m, T):
    """molecule, energy counted from its lowest level"""
    return qtr(m[0], T) * T / (m[3] * m[1]) / (1 - exp(-m[2] / T))


H2, HD, D2 = mol(MH, MH), mol(MH, MD), mol(MD, MD)


def factors(T):
    return log10((2 * qtr(MH * U, T)) ** 2 / q(H2, T)), -D0 / (R * T * log(10))


def exchange(T):
    return q(HD, T) ** 2 / (q(H2, T) * q(D2, T)) * exp(-(HD[2] - H2[2] / 2 - D2[2] / 2) / T)


if __name__ == "__main__":
    for T in (298.15, 3000, 4000):
        print(T, factors(T), sum(factors(T)), 10 ** sum(factors(T)), exchange(T))
    fig = Svg(660, 335)
    X, Y, W, HH = 62, 275, 240, 215

    def p(T, v):                       # T 1000..5000, log K -24..8
        return X + W * (T - 1000) / 4000, Y - HH * (v + 24) / 32

    fig.text(X + W / 2, 22, "H_2 ⇌ 2H", 15, weight="bold")
    fig.line(X, Y, X + W + 4, Y)
    fig.line(X, Y, X, Y - HH - 4)
    for T in range(1000, 5001, 1000):
        fig.line(p(T, 0)[0], Y, p(T, 0)[0], Y + 5)
        fig.text(p(T, 0)[0], Y + 21, str(T), 13)
    for v in range(-24, 9, 8):
        fig.line(X - 5, p(0, v)[1], X, p(0, v)[1])
        fig.text(X - 9, p(0, v)[1] + 5, str(v).replace("-", "−"), 13, anchor="end")
    fig.line(*p(1000, 0), *p(5000, 0), INK, 1, "2 4")
    g = [1000 + 4000 * i / 70 for i in range(71)]
    fig.path([p(T, factors(T)[0]) for T in g], OCHRE, 2.2, "8 4")
    fig.path([p(T, factors(T)[1]) for T in g], BLUE, 2.2, "2 4")
    fig.path([p(T, sum(factors(T))) for T in g], RED, 2.7)
    fig.text(*p(3000, 7.1), "number of states", 14, OCHRE)
    fig.text(*p(3050, -10.8), "energy factor", 14, BLUE, "start")
    fig.text(*p(2020, -4.2), "K", 16, RED, "end", weight="bold")
    fig.text(X + W / 2, Y + 45, "temperature / K", 13)
    fig.text(X + 6, 48, "log_{10}", 14, anchor="end")

    X2, W2 = 400, 235

    def r(T, k):                       # T 200..2000, K 2.5..4.25
        return X2 + W2 * (T - 200) / 1800, Y - HH * (k - 2.6) / 1.6

    fig.text(X2 + W2 / 2, 22, "H_2 + D_2 ⇌ 2HD", 15, weight="bold")
    fig.line(X2, Y, X2 + W2 + 4, Y)
    fig.line(X2, Y, X2, Y - HH - 4)
    for T in (500, 1000, 1500, 2000):
        fig.line(r(T, 0)[0], Y, r(T, 0)[0], Y + 5)
        fig.text(r(T, 0)[0], Y + 21, str(T), 13)
    for i in (3, 3.5, 4):
        fig.line(X2 - 5, r(0, i)[1], X2, r(0, i)[1])
        fig.text(X2 - 9, r(0, i)[1] + 5, str(i), 13, anchor="end")
    fig.line(*r(200, 4), *r(2000, 4), INK, 1, "2 4")
    fig.path([r(200 + 1800 * i / 70, exchange(200 + 1800 * i / 70)) for i in range(71)], RED, 2.7)
    a, b = r(298.15, exchange(298.15))
    fig.circle(a, b, 4, fill=RED, stroke=RED)
    fig.text(a + 10, b + 12, "3.26 at 298 K", 14, RED, "start")
    fig.text(*r(1500, 4.05), "limit 4", 14, anchor="start")
    fig.text(X2 + W2 / 2, Y + 45, "temperature / K", 13)
    fig.text(X2 - 2, 48, "K", 16, weight="bold")
    fig.save(__file__)
