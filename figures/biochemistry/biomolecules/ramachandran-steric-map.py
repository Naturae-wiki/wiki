"""Ramachandran plot of an alanine residue from hard-sphere contacts, computed on a 10 degree grid.

The backbone from one C-alpha to the next is built from standard bond lengths and angles; a pair of
angles is allowed if every contact that depends on phi or psi is longer than its limit (pm).
Used by content/biochemistry/biomolecules/protein-secondary-structure.md
"""
import sys
from math import cos, dist, radians, sin, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

NORMAL = {"CC": 320, "CO": 280, "CN": 290, "CH": 240, "OO": 280, "NO": 270, "HO": 240, "NN": 270, "HN": 240, "HH": 200}


def place(a, b, c, r, angle, torsion):
    """Atom d with |cd| = r, angle bcd and torsion abcd."""
    sub = lambda p, q: [i - j for i, j in zip(p, q)]
    cross = lambda p, q: [p[1]*q[2]-p[2]*q[1], p[2]*q[0]-p[0]*q[2], p[0]*q[1]-p[1]*q[0]]
    unit = lambda p: [i / sqrt(sum(k * k for k in p)) for i in p]
    bc = unit(sub(c, b))
    n = unit(cross(sub(b, a), bc))
    m = cross(n, bc)
    t, w = radians(angle), radians(torsion)
    v = (-r * cos(t), r * sin(t) * cos(w), r * sin(t) * sin(w))
    return [c[i] + v[0] * bc[i] + v[1] * m[i] + v[2] * n[i] for i in range(3)]


def residue(phi, psi):
    a = {"C0": [0, 0, 0], "N": [133, 0, 0]}
    a["CA0"] = [152 * cos(radians(117)), 152 * sin(radians(117)), 0]
    a["CA"] = place(a["CA0"], a["C0"], a["N"], 146, 122, 180)
    a["O0"] = place(a["CA"], a["N"], a["C0"], 123, 123, 0)
    a["H"] = place(a["CA0"], a["C0"], a["N"], 100, 119, 0)
    a["C"] = place(a["C0"], a["N"], a["CA"], 152, 111, phi)
    a["CB"] = place(a["C0"], a["N"], a["CA"], 153, 110, phi - 122)
    a["HA"] = place(a["C0"], a["N"], a["CA"], 109, 109, phi + 119)
    a["N1"] = place(a["N"], a["CA"], a["C"], 133, 117, psi)
    a["O"] = place(a["N"], a["CA"], a["C"], 123, 120, psi + 180)
    a["CA1"] = place(a["CA"], a["C"], a["N1"], 146, 122, 180)
    a["H1"] = place(a["CA"], a["C"], a["N1"], 100, 119, 0)
    return a


LEFT, SIDE, RIGHT = ("CA0", "C0", "O0", "H"), ("C", "CB", "HA"), ("N1", "O", "CA1", "H1")
PAIRS = ([(p, q) for p in LEFT for q in SIDE + RIGHT] + [("N", q) for q in RIGHT]
         + [(p, q) for p in ("CB", "HA") for q in RIGHT])


THREE_BONDS = ({("C0", q) for q in SIDE} | {("N", "N1"), ("N", "O")}
               | {(p, q) for p in ("CB", "HA") for q in ("N1", "O")})  # limits 20 pm smaller


def allowed(phi, psi, slack=0):
    a = residue(phi, psi)
    return all(dist(a[p], a[q]) >= NORMAL["".join(sorted(p[0] + q[0]))] - slack - 20 * ((p, q) in THREE_BONDS)
               for p, q in PAIRS)


if __name__ == "__main__":
    X = lambda v: 90 + (v + 180) * 1.0
    Y = lambda v: 400 - (v + 180) * 1.0
    fig = Svg(660, 460)
    count = [0, 0]
    for slack, color in ((20, "#cfdbe4"), (0, "#7f9fb6")):
        for psi in range(-175, 180, 10):
            run = None
            for phi in range(-175, 196, 10):
                ok = phi < 180 and allowed(phi, psi, slack)
                count[slack == 0] += ok
                if ok and run is None:
                    run = phi
                if not ok and run is not None:
                    fig.rect(X(run - 5), Y(psi + 5), phi - run, 10, fill=color, stroke="none")
                    run = None
    print("fractions", [c / 1296 for c in count])
    fig.rect(X(-180), Y(180), 360, 360, width=1.3)
    fig.line(X(0), Y(-180), X(0), Y(180), width=0.9, dash="3 4")
    fig.line(X(-180), Y(0), X(180), Y(0), width=0.9, dash="3 4")
    for v in range(-180, 181, 90):
        s = str(v).replace("-", "−")
        fig.text(X(v), 420, s)
        fig.text(82, Y(v) + 5, s, anchor="end")
    fig.text(X(0), 446, "φ / degrees")
    fig.text(X(-180), 28, "ψ / degrees", anchor="start")
    for phi, psi, n in ((-57, -47, 1), (-119, 113, 2), (-139, 135, 3), (57, 47, 4)):
        fig.circle(X(phi), Y(psi), 9, fill="#fbf8f2", stroke=RED)
        fig.text(X(phi), Y(psi) + 5, str(n), size=13, color=RED, weight="bold")
    for i, s in enumerate(("1  right-handed α helix", "2  parallel β sheet", "3  antiparallel β sheet",
                           "4  left-handed α helix")):
        fig.text(474, 90 + 26 * i, s, size=13, color=RED, anchor="start")
    fig.rect(474, 222, 20, 16, fill="#7f9fb6")
    fig.text(502, 235, "no contact too short", size=13, anchor="start")
    fig.rect(474, 250, 20, 16, fill="#cfdbe4")
    fig.text(502, 263, "limits 20 pm smaller", size=13, anchor="start")
    fig.rect(474, 278, 20, 16)
    fig.text(502, 291, "atoms collide", size=13, anchor="start")
    fig.save(__file__)
