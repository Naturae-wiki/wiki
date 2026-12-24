"""Computed day of photochemical smog in a closed box: NO, NO2 and O3 against time, with and without
organic vapours. Lumped mechanism with rounded rate constants (ppb, minutes), one morning charge.

Used by content/environmental-chemistry/atmosphere-and-climate/photochemical-smog.md
"""
import sys
from math import pi, sin
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

J, K, KP, KV, KN, KR, S = 0.5, 0.027, 12, 10, 16, 7, 0.04  # noon J and radical source; k in 1/(ppb min)


def run(voc, dt=0.05, f=1.0):
    no, no2, o3, oh, ho2, ro2 = 35.0 * f, 10.0 * f, 5.0, 0.0, 0.0, 0.0
    out = []
    for n in range(int(720 / dt) + 1):
        t = n * dt
        if n % int(12 / dt) == 0:
            out.append((6 + t / 60, no, no2, o3))
        sun = max(0, sin(pi * t / 720))
        j, src = J * sun, (S * sun if voc > 0 else 0)  # radicals come from the vapours
        for _ in range(4):  # radicals: steady state by iteration
            oh = (src + KP * ho2 * no) / (KV * voc + KN * no2 + 1e-6)
            ro2 = KV * voc * oh / (KP * no + KR * (ro2 + ho2) + 1e-6)
            ho2 = KP * ro2 * no / (KP * no + KR * (ro2 + ho2) + 1e-6)
        a, b, c, d = j * no2, K * no * o3, KP * (ro2 + ho2) * no, KN * oh * no2
        no += dt * (a - b - c)
        no2 += dt * (b + c - a - d)
        o3 += dt * (a - b)
        voc -= dt * KV * voc * oh
    return out


if __name__ == "__main__":
    fig = Svg(660, 330)
    A, B = run(0.0), run(200.0)
    top = 120
    for x0, title, data in ((55, "Nitrogen oxides alone", A), (380, "With organic vapours", B)):
        X = lambda h: x0 + 250 * (h - 6) / 12
        Y = lambda c: 280 - 235 * c / top
        fig.text(x0 + 125, 20, title, 15, weight="bold")
        for c in range(0, top + 1, 20):
            fig.line(x0, Y(c), x0 + 250, Y(c), "#cfc8bb", 0.9)
            fig.text(x0 - 6, Y(c) + 5, str(c), 13, anchor="end")
        for h in range(6, 19, 3):
            fig.line(X(h), 280, X(h), 285)
            fig.text(X(h), 300, str(h), 13)
        fig.line(x0, 280, x0 + 250, 280)
        for i, col, dash in ((1, INK, "2 4"), (2, BLUE, "8 4"), (3, RED, None)):
            fig.path([(X(r[0]), Y(r[i])) for r in data], col, 2.4, dash)
        fig.text(x0 + 125, 322, "hour of the day", 13)
    if len(sys.argv) > 1:
        for r, q in zip(A[::5], B[::5]):
            print([round(v, 1) for v in r + q])
        print("max O3", max(r[3] for r in A), max(B, key=lambda r: r[3]), "max NO2", max(B, key=lambda r: r[2]))
        for f in (0.5, 1, 2, 4):
            print("NOx x", f, [round(max(r[3] for r in run(v, 0.05, f)), 1) for v in (100.0, 200.0)])
    for x, y, s, c in ((200, 200, "NO", INK), (200, 252, "NO_2", BLUE), (319, 272, "O_3", RED),
                       (408, 200, "NO", INK), (590, 218, "NO_2", BLUE), (520, 110, "O_3", RED)):
        fig.text(x, y, s, 14, c)
    fig.raw(f'<text transform="translate(16 162) rotate(-90)" font-size="13" text-anchor="middle" fill="{INK}">'
            'mixing ratio / ppb</text>')
    fig.save(__file__)
