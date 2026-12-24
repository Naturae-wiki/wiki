"""Isotopic abundance against isotopic mass for silicon and bromine, with the mean mass as balance point.

Each stick stands at the mass of one isotope and is as tall as its atom fraction; the triangle marks the
abundance-weighted mean. Used by content/general-chemistry/atoms-and-amounts/relative-atomic-mass.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, RED, BLUE

# (mass number, mass in u, atom fraction), AME 2020 masses and CIAAW abundances
DATA = {"Silicon": ("Si", [(28, 27.97693, 0.922545), (29, 28.97649, 0.04672), (30, 29.97377, 0.030735)], 27.5, 30.5),
        "Bromine": ("Br", [(79, 78.91834, 0.5065), (81, 80.91629, 0.4935)], 78.4, 81.4)}

fig = Svg(660, 330, font=13)
BASE, TOP = 238, 62                      # y of 0 and of 100 %
for k, (name, (sym, iso, lo, hi)) in enumerate(DATA.items()):
    x0, x1 = 62 + 318 * k, 334 + 306 * k
    px = lambda m: x0 + (m - lo) / (hi - lo) * (x1 - x0)
    py = lambda f: BASE - f * (BASE - TOP)
    fig.text((x0 + x1) / 2, 24, name, 15, weight="bold")
    fig.line(x0, BASE, x1, BASE)
    fig.line(x0, BASE, x0, TOP)
    for f in (0, 0.5, 1):
        fig.line(x0 - 4, py(f), x0, py(f))
        fig.text(x0 - 8, py(f) + 4.5, f"{100 * f:.0f}", 13, anchor="end")
    for m in range(int(lo) + 1, int(hi) + 1):
        fig.line(px(m), BASE, px(m), BASE + 5)
        if abs(m - sum(a * f for _, a, f in iso)) > 0.3:
            fig.text(px(m), BASE + 20, str(m), 13)
    for a, m, f in iso:
        fig.rect(px(m) - 3.5, py(f), 7, BASE - py(f), fill=BLUE, stroke="none")
        fig.text(px(m), py(f) - 10, f"^{{{a}}}{sym}  {100 * f:.2f}%", 13)
    mean = sum(m * f for _, m, f in iso)
    x = px(mean)
    fig.raw(f'<polygon points="{x:.1f},{BASE + 3} {x - 9:.1f},{BASE + 21} {x + 9:.1f},{BASE + 21}" fill="{RED}"/>')
    fig.text(x, BASE + 38, f"mean {mean:.3f}", 13, RED, weight="bold")
    fig.text((x0 + x1) / 2, 308, "relative isotopic mass", 13)
fig.raw('<text x="18" y="150" font-size="13" text-anchor="middle" transform="rotate(-90 18 150)" '
        'fill="#2b2724">atoms in 100</text>')
fig.save(__file__)
