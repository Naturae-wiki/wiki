import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig, (a, c) = plt.subplots(1, 2, figsize=(9.6, 4.5), gridspec_kw=dict(width_ratios=[1, 1.35]))
# Left: from above, very coarse pixels: f = 10 px, b = 0.5 m, so Z = 5/d
f, b = 10, 0.5
def cell(uL, uR):
    # rays X = Z t (left camera) and X = b + Z t (right camera), borders at half pixels
    pts = []
    for l, r in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5)):
        z = b / ((uL + l - uR - r) / f)
        pts.append((z * (uL + l) / f, z))
    return np.array(pts)
for uL, uR, col, h in ((2, -2, BLUE, "//"), (1, -1, RED, "\\\\")):
    p = cell(uL, uR)
    a.fill(p[:, 0], p[:, 1], facecolor=col, alpha=0.35, edgecolor="none")
    a.fill(p[:, 0], p[:, 1], facecolor="none", edgecolor=col, lw=1.6)
    for l in (-.5, .5):
        t = (uL + l) / f; a.plot([0, 3.7 * t], [0, 3.7], color=col, lw=0.7, ls=":" if col == RED else "--")
        t = (uR + l) / f; a.plot([b, b + 3.7 * t], [0, 3.7], color=col, lw=0.7, ls=":" if col == RED else "--")
    z = b * f / (uL - uR)
    print("cell d", uL - uR, "Z", z, "from", p[:, 1].min(), "to", p[:, 1].max())
    a.text(0.98, z, f"d = {uL-uR} px", color=col, va="center")
a.plot([0, b], [0, 0], "^", color=INK, ms=11)
a.plot([0, b], [-0.2, -0.2], color=INK, lw=1); a.text(b / 2, -0.27, "b = 0.5 m", ha="center", va="top")
a.set_xlim(-0.75, 1.75); a.set_ylim(-0.55, 3.7); a.set_aspect("equal")
a.set_xticks([]); a.set_yticks([0, 1, 2, 3]); a.set_ylabel("depth Z (m)")
a.spines["bottom"].set_visible(False)

F, B, sd, st, cc = 1000, 0.12, 0.25, 1e-10, 299792458 / 1.0003
Z = np.geomspace(1, 50, 12)
c.loglog(Z, Z**2 * sd / (F * B) * 1e3, color=BLUE, lw=2)
c.loglog(Z, Z**2 * sd / (F * 4 * B) * 1e3, color=BLUE, lw=1.6, ls="--")
c.loglog(Z, 0 * Z + cc * st / 2 * 1e3, color=RED, lw=2, ls="-.")
c.text(9, 330, "stereo, b = 0.12 m", color=BLUE, ha="right")
c.text(14, 60, "stereo, b = 0.48 m", color=BLUE)
c.text(1.05, 18.5, "lidar, 0.1 ns", color=RED)
c.set_xlabel("depth or range (m)"); c.set_ylabel("standard deviation (mm)")
c.set_xticks([1, 2, 5, 10, 20, 50], ["1", "2", "5", "10", "20", "50"])
c.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1000"]); c.minorticks_off()
c.set_xlim(1, 50); c.set_ylim(0.5, 6000)
if __name__ == "__main__":
    for z in (2, 5, 10, 20): print(z, "d", F * B / z, "sig mm", z**2 * sd / F / B * 1e3, "lidar ns", 2 * z / cc * 1e9)
    print("lidar sig mm", cc * st / 2 * 1e3, "cross", (cc * st / 2 * F * B / sd)**.5, "4b", (cc * st / 2 * F * 4 * B / sd)**.5)
    print("d=6+-1", 120 / 5, 120 / 7, "toe-in .01deg px", F * np.radians(.01), "bias at 10 m", 120 / 12 - 120 / (12 + F * np.radians(.01)), 100 * F * np.radians(.01) / 120)
    print("beam .2deg @20", 20 * np.radians(.2), "pixel @20", 20 / F, "phase range 10MHz", cc / 2 / 10e6, "1 deg", cc/2/10e6/360)
    print("1 mm ns", 2e-3 / cc * 1e12, "1ns", cc*1e-9/2)
    r = np.random.default_rng(0); d = 6 + .25 * r.normal(size=400000); print("MC", (120 / d).std(), (120 / d).mean())
fig.tight_layout()
save(fig)
