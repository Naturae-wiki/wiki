"""Left: line profiles from the solar limb law with mu replaced by 1/(1+eta), for three line strengths eta0 = 1, 30,
3000 and a Voigt profile with damping 0.01 (illustrative numbers). Right: the source function against continuum
optical depth, with the points seen in the continuum, in the wing and in the core.
Used by content/solar-physics/solar-atmosphere/solar-spectrum-and-fraunhofer-lines.md"""
import sys
from math import cos, exp, log10, pi
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, GREY


def voigt(v, a=0.01, n=1600, top=16.0):
    """H(a, v) = (1/sqrt(pi)) int_0^inf exp(-a t - t^2/4) cos(v t) dt, by the trapezium rule."""
    h = top / n
    s = 0.5
    for i in range(1, n):
        t = i * h
        s += exp(-a * t - t * t / 4) * cos(v * t)
    return s * h / pi**0.5


def ratio(eta):
    m = 1 / (1 + eta)
    return 0.30 + 0.93 * m - 0.23 * m * m


d = Diagram(760, 370)
Y0, H = 290, 230
X0, W, VM = 60, 340, 12


def x(v):
    return X0 + (v + VM) / (2 * VM) * W


def y(r):
    return Y0 - r / 1.2 * H


d.axes(X0, Y0, W, H, [((v + VM) / (2 * VM), str(v).replace("-", "−")) for v in (-10, -5, 0, 5, 10)],
       [(r / 1.2, f"{r:.1f}") for r in (0, 0.3, 0.6, 0.9)], size=13)
d.text(X0 + W / 2, Y0 + 40, "distance from line centre (Doppler widths)", size=13)
d.text(X0 - 40, Y0 - H - 20, "intensity / continuum", size=13, anchor="start")
vs = [i * 0.25 for i in range(0, 49)]
Hv = [voigt(v) for v in vs]
for eta0, col, dash in ((1, GREEN, "2 4"), (30, BLUE, "8 4"), (3000, RED, None)):
    r = [ratio(eta0 * h) for h in Hv]
    pts = [(x(-v), y(q)) for v, q in zip(vs[::-1], r[::-1])] + [(x(v), y(q)) for v, q in zip(vs[1:], r[1:])]
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    d.shapes.append('<path d="M' + " L".join("%.1f %.1f" % p for p in pts)
                    + f'" fill="none" stroke="{col}" stroke-width="2.5"{extra}/>')
d.text(x(0), y(1.0) - 14, "strength 1 (dotted), 30 (dashed), 3000 (solid)", size=13)

XR, WR = 480, 250


def u(t):
    return (log10(t) + 3) / 3.5


d.axes(XR, Y0, WR, H, [(u(t), s) for t, s in ((0.001, "0.001"), (0.01, "0.01"), (0.1, "0.1"), (1, "1"))],
       [(r / 1.2, f"{r:.1f}") for r in (0, 0.3, 0.6, 0.9)], size=13)
d.text(XR + WR / 2, Y0 + 40, "continuum optical depth", size=13)
d.text(XR - 40, Y0 - H - 20, "source function / continuum intensity", size=13, anchor="start")


def S(t):
    return 0.30 + 0.93 * t - 0.115 * t * t


ts = [10 ** (-3 + i * 0.07) for i in range(0, 44)]
d.shapes.append('<path d="M' + " L".join("%.1f %.1f" % (XR + u(t) * WR, y(S(t))) for t in ts)
                + f'" fill="none" stroke="{INK}" stroke-width="2.5"/>')
for t, s, dx, dy, an, col in ((1, "continuum", -10, -4, "end", INK), (1 / 4, "wing, η = 3", -10, -8, "end", BLUE),
                              (1 / 301, "core, η = 300", -10, -16, "start", RED)):
    d.node(XR + u(t) * WR, y(S(t)), "", r=5.5, fill=col, stroke=col)
    d.text(XR + u(t) * WR + dx, y(S(t)) + dy, s, size=13, anchor=an, color=col)
d.save(__file__)
