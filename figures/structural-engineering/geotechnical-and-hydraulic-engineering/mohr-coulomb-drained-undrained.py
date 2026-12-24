import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save


def circle(ax, s3, s1, **kw):
    t = np.linspace(0, np.pi, 30)
    ax.plot((s1 + s3) / 2 + (s1 - s3) / 2 * np.cos(t), (s1 - s3) / 2 * np.sin(t), **kw)


fig, (a, b) = plt.subplots(2, 1, figsize=(7.6, 6.3))
# Top: two drained tests, (100, 310) and (300, 850) kPa
N = (850 - 310) / (300 - 100)
c = (310 - N * 100) / (2 * np.sqrt(N))
phi = 2 * np.arctan(np.sqrt(N)) - np.pi / 2
for s3, s1 in ((100, 310), (300, 850)):
    circle(a, s3, s1, color=BLUE)
    C, R = (s1 + s3) / 2, (s1 - s3) / 2
    x, y = C - R * np.sin(phi), R * np.cos(phi)
    a.plot([C, x], [0, y], ls=":", color=INK, lw=1)
    a.plot(x, y, "o", color=RED)
x = np.array([0, 700])
a.plot(x, c + x * np.tan(phi), color=RED, lw=2.4)
a.text(395, 262, "c′ + σ′ tan φ′", color=RED, ha="right")
a.text(250, 40, "test 1", color=BLUE, ha="center")
a.text(640, 90, "test 2", color=BLUE, ha="center")
a.set(xlim=(0, 900), ylim=(0, 360), xlabel="σ′ (kPa)", ylabel="τ (kPa)")
# Bottom: undrained tests on clay, consolidated at 200 kPa, phi' = 25 deg, c' = 0
Nc = (1 + np.sin(np.radians(25))) / (1 - np.sin(np.radians(25)))
e3 = 120 / (Nc - 1)
circle(b, e3, e3 + 120, color=BLUE)
circle(b, 200, 320, color=INK, ls="--")
circle(b, 300, 420, color=INK, ls="--")
b.plot([0, 220], [0, 220 * np.tan(np.radians(25))], color=RED, lw=2.4)
b.axhline(60, color=INK, lw=1, ls=":")
b.text(135, 20, "effective", color=BLUE, ha="center")
b.text(260, 20, "total 200", ha="center")
b.text(362, 20, "total 300", ha="center")
b.text(446, 64, "cu", ha="right")
b.text(150, 88, "σ′ tan 25°", color=RED, ha="right")
b.set(xlim=(0, 450), ylim=(0, 120), xlabel="σ or σ′ (kPa)", ylabel="τ (kPa)")
for ax in (a, b):
    ax.set_aspect("equal")
a.set(xticks=range(0, 901, 200), yticks=(0, 100, 200, 300))
b.set(xticks=range(0, 401, 100), yticks=(0, 50, 100))
fig.tight_layout()
save(fig)
print(N, c, np.degrees(phi), e3, 200 - e3, [((s1+s3)/2-(s1-s3)/2*np.sin(phi), (s1-s3)/2*np.cos(phi)) for s3, s1 in ((100,310),(300,850))])
