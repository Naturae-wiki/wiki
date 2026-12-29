import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

# Model data of the page (invented, realistic). Temperatures in degrees Celsius.
T = np.linspace(-200, 60, 40)
slow = 300 + 1000 * np.exp(-(T + 273) / 120)  # yield strength in a slow test, MPa
fast = slow + 60                              # at the strain rate of the impact test
SF, C = 1200, 2.5                             # cleavage stress (MPa), constraint factor at the notch
E = 78 + 72 * np.tanh((T + 10) / 30)          # Charpy energy, J

fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.2))
a.axhline(SF, color=RED, lw=2, ls="--")
a.plot(T, slow, color=INK, lw=1.8)
a.plot(T, C * slow, color=INK, lw=1.8)
a.plot(T, C * fast, color=BLUE, lw=1.8, ls="-.")
for rate, col in ((0, INK), (60, BLUE)):
    t = -120 * np.log((SF / C - rate - 300) / 1000) - 273
    print("transition", t)
    a.plot([t, t], [0, SF], color=col, lw=0.9, ls=":")
    a.plot(t, SF, "o", color=col, ms=6)
a.text(-196, 1235, "cleavage stress", color=RED)
a.text(-196, 400, "smooth, slow")
a.text(-128, 1750, "notch, impact", color=BLUE)
a.text(-196, 1400, "notch, slow", color=INK)
a.set(xlim=(-200, 60), ylim=(0, 2400), xlabel="T (°C)", ylabel="peak stress (MPa)",
      yticks=(0, 1200, 2400), xticks=(-200, -100, 0))
b.plot(T, E, color=INK, lw=2)
t27 = -10 + 30 * np.arctanh((27 - 78) / 72)
print("T27", t27)
for t, e, lab, off in ((t27, 27, "27 J, −37 °C", (-88, 4)), (-10, 78, "midpoint, −10 °C", (-116, 0))):
    b.plot(t, e, "o", color=BLUE, ms=6)
    b.annotate(lab, (t, e), xytext=off, textcoords="offset points", color=BLUE)
b.axhline(6, color=INK, lw=0.8, ls=":")
b.axhline(150, color=INK, lw=0.8, ls=":")
b.text(-116, 137, "upper shelf")
b.text(0, 11, "lower shelf")
b.set(xlim=(-120, 60), ylim=(0, 165), xlabel="T (°C)", ylabel="energy (J)", xticks=range(-120, 61, 60), yticks=(0, 50, 100, 150))
fig.tight_layout()
save(fig)
