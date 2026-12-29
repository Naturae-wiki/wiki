import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

# Welded I-section 300 x 150, flanges 11, web 7 (mm), 235 MPa, E = 210 GPa
SY, E, L = 235.0, 210e3, 9000.0
I = (150 * 300**3 - 143 * 278**3) / 12
Mp = SY * (150 * 11 * 289 + 7 * 278**2 / 4)
fig, (a, b) = plt.subplots(1, 2, figsize=(9.8, 4.2), width_ratios=[1.15, 1])
prof = [("first yield", [235, -235], [-1, 1]),
        ("partly plastic", [235, 235, -235, -235], [-1, -0.5, 0.5, 1]),
        ("fully plastic", [235, 235, -235, -235], [-1, 0, 0, 1])]
for i, (lab, s, y) in enumerate(prof):
    x0 = 3 * i
    xs = x0 + np.array(s) / 235
    a.fill_betweenx(y, x0, xs, color=RED, alpha=0.2, lw=0)
    a.plot(xs, y, color=RED)
    a.plot([x0, x0], [-1, 1], color=INK, lw=1.2)
    for e in (-1, 1):
        a.plot([x0, x0 - e], [e, e], color=RED, lw=1.2)
    a.text(x0, 1.18, lab, ha="center")
    a.text(x0, -1.42, ("$M_Y$", "$1.375\\,M_Y$", "$M_P=1.5\\,M_Y$")[i], ha="center")
a.text(5.5, 0.45, "C", ha="center")
a.text(6.5, -0.55, "T", ha="center")
a.set(xlim=(-1.3, 7.3), ylim=(-1.6, 1.5))
a.axis("off")
w1, w2 = 12 * Mp / L**2, 16 * Mp / L**2
d1 = w1 * L**4 / (384 * E * I)
d2 = d1 + 5 * (w2 - w1) * L**4 / (384 * E * I)
b.plot([0, d1, d2, 75], [0, w1, w2, w2], color=RED)
wy = 12 * SY * I / 150 / L**2
b.plot([wy * L**4 / (384 * E * I)], [wy], "s", color=BLUE)
b.plot([d1, d2], [w1, w2], "o", color=INK)
b.text(23.5, wy - 1.8, "first yield", color=BLUE)
b.text(26, w1 - 0.8, "hinges at both ends")
b.text(d2 - 3, w2 + 1.1, "third hinge at midspan: collapse", ha="center")
b.set(xlim=(0, 78), ylim=(0, 33), xlabel="midspan deflection (mm)", ylabel="load w (kN/m)", xticks=(0, 25, 50, 75), yticks=(0, 10, 20, 30))
fig.tight_layout(w_pad=2)
save(fig)
print("I", I, "S", I / 150, "Z", Mp / SY, "ratio", Mp / SY / (I / 150), "My", SY * I / 150 / 1e6, "Mp", Mp / 1e6)
print("wy", wy, "w1", w1, "w2", w2, "d", wy * L**4 / (384 * E * I), d1, d2, w2 / wy)
print("ss", 8 * SY * I / 150 / L**2, 8 * Mp / L**2, "shear", w2 * L / 2 / (278 * 7), w2 * L / 2e3, 0.577 * 235)
r = np.sqrt(2) - 1
print("propped", 2 * (1 + r) / (r * (1 - r)), 2 * 1.5 / 0.25)
print("end rotation at collapse (rad)", (w2 - w1) * L**3 / (24 * E * I))
