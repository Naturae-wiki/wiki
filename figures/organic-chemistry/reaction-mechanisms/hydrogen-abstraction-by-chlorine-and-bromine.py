"""Energy along hydrogen abstraction by Cl and Br from a primary (ethane, 423 kJ/mol) and a tertiary
(2-methylpropane, 404 kJ/mol) C-H bond, with the one-parameter curve E(x) = 4 G x (1 - x) + H x, G = 15 kJ/mol,
and the monohalogenation products of 2-methylpropane from relative rates per hydrogen.
Used by organic-chemistry/reaction-mechanisms/radical-halogenation-of-alkanes."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

G = 15.0
CH = {"primary": 423.0, "tertiary": 404.0}
HX = {"Cl": 431.6, "Br": 366.2}
RATE = {"Cl": 5.0, "Br": 1600.0}          # tertiary to primary, per hydrogen

fig = Svg(660, 470)
Y = lambda e: 215 - 2.2 * e
for x0, hal in ((62, "Cl"), (380, "Br")):
    fig.text(x0 + 120, 22, f"R–H + {hal}• → R• + H–{hal}", 15, weight="bold")
    fig.line(x0, Y(-32), x0, Y(68))
    for e in (-20, 0, 20, 40, 60):
        fig.line(x0 - 5, Y(e), x0, Y(e), width=1.2)
        fig.text(x0 - 9, Y(e) + 5, str(e).replace("-", "−"), 13, anchor="end")
    fig.line(x0, Y(0), x0 + 200, Y(0), "#b8ae9f", 1, "2 4")
    for kind, color, dash in (("primary", RED, "7 4"), ("tertiary", BLUE, None)):
        dh = CH[kind] - HX[hal]
        E = lambda x: 4 * G * x * (1 - x) + dh * x
        xt = 0.5 + dh / (8 * G)
        X = lambda x: x0 + 12 + 180 * x
        fig.path([(X(k / 60), Y(E(k / 60))) for k in range(61)], color, 2.4, dash)
        fig.circle(X(xt), Y(E(xt)), 4.5, color, color)
        fig.text(X(1) + 6, Y(dh) + 5 , f"{dh:+.0f}".replace("-", "−"), 13, color, "start")
        print(hal, kind, round(dh, 1), "barrier", round(E(xt), 1), "at x =", round(xt, 2))
fig.raw(f'<text transform="translate(16,{Y(18):.0f}) rotate(-90)" font-size="13" fill="{INK}" text-anchor="middle">energy (kJ/mol)</text>')
fig.text(162, 302, "progress of H transfer", 13)
fig.text(480, 302, "progress of H transfer", 13)
fig.line(196, 66, 226, 66, RED, 2.4, "7 4")
fig.text(232, 71, "primary C–H", 13, RED, "start")
fig.line(196, 86, 226, 86, BLUE, 2.4)
fig.text(232, 91, "tertiary C–H", 13, BLUE, "start")
fig.circle(211, 106, 4.5, INK, INK)
fig.text(232, 111, "transition state", 13, anchor="start")

fig.line(14, 318, 646, 318, "#d0c7ba", 1)
fig.text(330, 342, "Products of (CH_3)_3CH: 1 tertiary H against 9 primary H", 14, weight="bold")
for y, hal, name in ((358, "Cl", "chlorination"), (398, "Br", "bromination")):
    t = RATE[hal] / (RATE[hal] + 9)
    fig.text(120, y + 20, name, 14, anchor="end")
    w = 500 * t
    fig.rect(130, y, w, 28, fill=BLUE, stroke=INK, width=1)
    if w < 499:
        fig.rect(130 + w, y, 500 - w, 28, fill="#e7c9bf", stroke=INK, width=1)
    fig.text(130 + min(w, 500) / 2, y + 20, f"tertiary {100 * t:.{0 if hal == 'Cl' else 1}f}%", 14, "#ffffff", weight="bold")
    if hal == "Cl":
        fig.text(130 + w + (500 - w) / 2, y + 20, f"primary {100 - 100 * t:.0f}%", 14, weight="bold")
    else:
        fig.text(630, y + 46, f"primary {100 - 100 * t:.1f}%", 13, anchor="end")
fig.save(__file__)
