import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

f, cx, cy, k1 = 1000, 640, 480, -0.2
P = np.array([5, -1, 0.3])                       # world: x forward, y left, z up (m)
Rcw = np.array([[0, -1, 0], [0, 0, -1], [1, 0, 0]])
X, Y, Z = Rcw @ (P - np.array([0, 0, 1.5]))
xn, yn = X / Z, Y / Z

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.9), gridspec_kw=dict(width_ratios=[1.35, 1]))
# Left: side view, camera frame (Z right, Y down), to scale, image plane at Z = 1 m
a.plot([0, 5.5], [0, 0], color=INK, lw=0.9, ls="--")
a.plot([0, Z], [0, Y], color=RED, lw=1.5)
a.plot([Z, Z], [0, Y], color=INK, lw=1, ls=":")
a.plot([1, 1], [-0.55, 0.55], color=BLUE, lw=2.2)
a.plot([0], [0], "o", color=INK, ms=7)
a.plot([Z], [Y], "s", color=RED, ms=7)
a.plot([1], [yn], "o", color=RED, ms=5)
arrow(a, (0, 0), (0, 0.8), lw=1.4)
a.plot([-0.4, 5.5], [1.5, 1.5], color=INK, lw=1.4)
a.text(0, -0.2, "centre C", ha="center")
a.text(1.0, -0.65, "plane Z = 1 m", ha="center", color=BLUE)
a.text(0.9, 0.42, "y = 0.24", ha="right", va="center", fontsize=10)
a.text(5.1, 0.6, "Y = 1.2 m", va="center")
a.text(5.15, 1.27, "P", ha="left", va="center", color=RED)
a.text(3.1, -0.15, "Z = 5 m, optical axis", ha="center")
a.text(-0.1, 0.75, "Y", ha="right", va="center")
a.text(2.5, 1.72, "floor", ha="center", va="center")
bare(a); a.set_xlim(-0.6, 6.2); a.set_ylim(1.9, -0.95)

# Right: the image, ideal grid and the same grid with barrel distortion
def dist(x, y):
    q = 1 + k1 * (x * x + y * y)
    return x * q, y * q
s = np.linspace(-1, 1, 13)
for i, x0 in enumerate(np.linspace(-0.6, 0.6, 7)):
    x, y = np.full(13, x0), 0.4 * s
    b.plot(cx + f * x, cy + f * y, color=INK, lw=0.8, ls=":", label="ideal" if i == 0 else None)
    u, v = dist(x, y)
    b.plot(cx + f * u, cy + f * v, color=BLUE, lw=1.3, label="distorted" if i == 0 else None)
for y0 in np.linspace(-0.4, 0.4, 5):
    x, y = 0.6 * s, np.full(13, y0)
    b.plot(cx + f * x, cy + f * y, color=INK, lw=0.8, ls=":")
    u, v = dist(x, y)
    b.plot(cx + f * u, cy + f * v, color=BLUE, lw=1.3)
b.plot([cx], [cy], "+", color=INK, ms=11, mew=2)
b.plot([cx + f * xn], [cy + f * yn], "o", color=RED, ms=6)
b.text(855, 700, "P", color=RED, va="bottom")
b.set_aspect("equal"); b.set_xlim(0, 1280); b.set_ylim(960, 0)
b.set_xticks([0, 640, 1280]); b.set_yticks([0, 480, 960])
b.set_xlabel("u (px)"); b.set_ylabel("v (px)")
b.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False)
if __name__ == "__main__":
    print("cam", X, Y, Z, "uv", cx + f * xn, cy + f * yn)
    xd, yd = dist(xn, yn); r2 = xn**2 + yn**2
    print("r2", r2, "factor", 1 + k1 * r2, "uv dist", cx + f * xd, cy + f * yd, "shift", f * np.hypot(xd - xn, yd - yn))
    print("fov h", 2 * np.degrees(np.arctan(.64)), "v", 2 * np.degrees(np.arctan(.48)))
    r2 = .64**2 + .48**2; print("corner r", r2**.5, "shift", f * r2**.5 * k1 * r2)
    # inversion by fixed point
    x, y = xd, yd
    for i in range(5):
        q = 1 + k1 * (x * x + y * y); x, y = xd / q, yd / q; print(i, x, y)
    print("floor: ground dist if P taken on floor", 1.5 / yn, "lateral", 1.5 / yn * xn)
fig.tight_layout()
save(fig)
