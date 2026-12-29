"""Left: the 11 classical Milky Way satellites seen along their best-fitting plane (positions from the
Local Volume Database: right ascension, declination, distance). Right: circular speed at the 3D
half-light radius, sqrt(3) sigma at 4/3 R_half, of the dwarf spheroidals, against NFW haloes.
Used by extragalactic-astronomy/local-group/satellite-galaxies-and-small-scale-problems."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import numpy as np
from diagram import Diagram, INK, RED, BLUE

SAT = {  # ra, dec (deg), distance (kpc), projected half-light radius (pc), dispersion (km/s)
    "LMC": (78.76, -69.19, 49.6, 0, 0),
    "SMC": (16.25, -72.42, 62.1, 0, 0),
    "Sagittarius": (284.10, -30.55, 26.3, 0, 0),
    "Fornax": (39.97, -34.51, 142.6, 695, 12.10),
    "Leo I": (152.11, 12.31, 258.2, 229, 9.29),
    "Sculptor": (15.02, -33.72, 84.0, 223, 9.20),
    "Leo II": (168.36, 22.15, 208.9, 148, 7.53),
    "Sextans": (153.27, -1.62, 85.9, 486, 7.90),
    "Carina": (100.41, -50.96, 103.7, 244, 6.60),
    "Ursa Minor": (227.24, 67.22, 70.2, 250, 8.86),
    "Draco": (260.06, 57.92, 81.5, 220, 9.55),
}
T = np.array([[-0.0548755604, -0.8734370902, -0.4838350155],  # equatorial (J2000) to Galactic axes
              [0.4941094279, -0.4448296300, 0.7469822445],
              [-0.8676661490, -0.1980763734, 0.4559837762]])
a, b, D = np.array([v[:3] for v in SAT.values()]).T
a, b = np.radians(a), np.radians(b)
P = (T @ np.array([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)]) * D).T - [8.2, 0, 0]
C = P.mean(0)
w, v = np.linalg.eigh((P - C).T @ (P - C) / len(P))
print("rms thickness %.1f kpc, c/a %.3f" % (w[0] ** 0.5, (w[0] / w[2]) ** 0.5))
n = v[:, 0] * np.sign(v[0, 0])
e = np.cross(n, [0, 0, 1.0]); e /= np.linalg.norm(e)      # line of sight: in the plane and horizontal
x_ax = np.cross([0, 0, 1.0], e); X, Z = P @ x_ax, P[:, 2]   # Galactic disc is then edge-on too

d = Diagram(760, 460)
d.text(185, 16, "(a) plane seen edge-on", bold=True)
d.text(555, 16, "(b) inner masses", bold=True)
pa = lambda x, z: (185 + x * 0.72, 66 + (250 - z) * 0.72)  # 0.72 px per kpc on both axes
d.axes(55, 406, 260, 340, [((pa(q, 0)[0] - 55) / 260, q) for q in (-150, 0, 150)],
       [((406 - pa(0, q)[1]) / 340, q) for q in (-200, -100, 0, 100, 200)],
       "distance along the disc (kpc)", "height above the disc (kpc)")
nx, nz = n @ x_ax, n[2]
s = np.array([-215, 240])
c0 = C @ x_ax * nx + C[2] * nz
r = w[0] ** 0.5
for o, st in ((-r, "2 4"), (0, "7 4"), (r, "2 4")):
    d.line([pa(((c0 + o) - z * nz) / nx, z) for z in s], color=RED, dash=st)
d.line([pa(-15, 0), pa(15, 0)], lw=5)
d.line([(200, pa(0, 0)[1]), (228, pa(0, 0)[1])], lw=0.8)
d.text(232, pa(0, 0)[1], "disc", size=13, anchor="start")
LAB = {"Leo I": (-9, 0, "end"), "Leo II": (32, 0, "start"), "Fornax": (-9, 0, "end"), "Sculptor": (-9, 0, "end"),
       "LMC": (9, -1, "start"), "SMC": (9, 4, "start")}
for k, xx, zz in zip(SAT, X, Z):
    px, py = pa(xx, zz)
    d.node(px, py, r=4, fill=BLUE, stroke=BLUE)
    if k in LAB:
        q = LAB[k]
        d.text(px + q[0], py + q[1], k, size=13, anchor=q[2])

G, H = 4.30091e-6, 67.4e-3   # kpc (km/s)^2 / Msun ; km/s/kpc
def nfw(M, c, rr):
    R = (G * M / (100 * H ** 2)) ** (1 / 3)
    m = lambda x: np.log(1 + x) - x / (1 + x)
    return np.sqrt(G * M * m(rr * c / R) / m(c) / rr)
pb = lambda x, y: (420 + x * 270 / 1.25, 406 - y * 340 / 45)
d.axes(420, 406, 270, 340, [(q / 1.25, q) for q in (0, 0.5, 1)], [(q / 45, q) for q in (0, 10, 20, 30, 40)],
       "radius (kpc)", "circular speed (km/s)")
rr = np.linspace(0, 1, 26)[1:] ** 2 * 1.2
for M, c, st, lab in ((1e9, 16, "2 4", "10⁹"), (1e10, 13, "7 4", "10¹⁰"), (1e11, 10.5, None, "10¹¹")):
    d.line([pb(0, 0)] + [pb(q, y) for q, y in zip(rr, nfw(M, c, rr))], color=RED, lw=1.8, dash=st)
    d.text(pb(1.2, 0)[0] + 5, pb(0, nfw(M, c, 1.2))[1], lab, color=RED, size=14, anchor="start")
    print(M, "V(0.294) %.1f V(0.927) %.1f Vmax %.1f" % (*nfw(M, c, np.array([.2937, .927])), nfw(M, c, np.linspace(.1, 60, 3000)).max()))
LAB = {"Draco": (-14, -17, "end"), "Fornax": (0, 16, "middle"), "Sextans": (0, 16, "start"), "Carina": (2, 16, "start")}
for k, q in SAT.items():
    if q[4]:
        px, py = pb(4 / 3 * q[3] / 1000, 3 ** 0.5 * q[4])
        d.box(px - 4, py - 4, 8, 8, fill=BLUE, stroke=BLUE)
        if k in LAB:
            o = LAB[k]
            d.text(px + o[0], py + o[1], k, size=13, anchor=o[2])
d.save(__file__)
