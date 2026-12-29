"""Two consecutive sunspot cycles: a synthetic butterfly diagram and the signed sunspot number.

Top: spot groups drawn at random from the average cycle shape and the mean latitude law
28 deg * exp(-t/90 months), levelling off at 7 deg (Hathaway 2015); the scatter in latitude is
chosen by hand. Markers show the polarity of the leading spots (Hale's law).
Bottom: the same average cycle with alternating sign, and a schematic north polar field.
Used by content/solar-physics/solar-magnetism/solar-cycle.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

plt.rcParams["svg.fonttype"] = "none"
plt.rcParams["font.family"] = "sans-serif"
P, T0 = 132, -4


def number(m):
    """Average cycle, m in months after the minimum."""
    s = np.clip((m - T0) / 56, 1e-6, None)
    return 195 * s**3 / (np.exp(s**2) - 0.8)


def latitude(m):
    return np.maximum(28 * np.exp(-(m - T0) / 90), 7)


rng = np.random.default_rng(7)
fig, (a, b) = plt.subplots(2, 1, figsize=(7.4, 6.2), sharex=True, height_ratios=[1.25, 1])
grid = np.arange(-4, 160)
w = number(grid) / number(grid).sum()
for k in (-1, 0, 1):
    m = rng.choice(grid, 85, p=w)
    lat = latitude(m) + rng.normal(0, 3.4, m.size)
    hemi = rng.choice([-1, 1], m.size)
    yr = (m + k * P) / 12
    ok = (yr > 0) & (yr < 22) & (lat > 1)
    for h in (1, -1):
        plus = h * (-1) ** k > 0
        q = ok & (hemi == h)
        a.plot(yr[q], h * lat[q], "o" if plus else "s", ms=4.6 if plus else 4.2,
               mfc=RED if plus else "none", mec=RED if plus else BLUE, mew=1, ls="none")
    t = np.arange(-4, 150, 4)
    x = (t + k * P) / 12
    v = (x >= 0) & (x <= 22)
    for h in (1, -1):
        a.plot(x[v], h * latitude(t[v]), color=INK, lw=1.6)
a.axhline(0, color=INK, lw=0.7)
a.set(ylim=(-42, 48), yticks=[-30, -15, 0, 15, 30], ylabel="latitude (degrees)")
a.plot([1.2], [44], "o", ms=5, mfc=RED, mec=RED)
a.text(1.6, 44, "leading spot +", va="center")
a.plot([8.2], [44], "s", ms=5, mfc="none", mec=BLUE)
a.text(8.6, 44, "leading spot −", va="center")
a.plot([15, 16], [44, 44], color=INK, lw=1.6)
a.text(16.3, 44, "mean latitude", va="center")

t = np.arange(0, 265, 4)
R = sum((-1) ** k * number(t - k * P) * (t - k * P > T0) for k in (-1, 0, 1))
b.plot(t / 12, R, color=INK)
knots = [0, 50, 132, 182, 264]
ph = np.interp(t, knots, np.pi * np.array([0, .5, 1, 1.5, 2]))
b.plot(t / 12, 60 * np.cos(ph), color=BLUE, ls="--")
b.axhline(0, color=INK, lw=0.7)
b.text(6.3, 95, "sunspot number, with sign")
b.text(8.6, -90, "north polar field\n(schematic)", color=BLUE, ha="center", va="center")
b.set(ylim=(-115, 118), yticks=[-100, -50, 0, 50, 100], xlim=(0, 22), xticks=[0, 5.5, 11, 16.5, 22],
      xlabel="years after a minimum", ylabel="signed number")
fig.subplots_adjust(hspace=0.12)
save(fig)

# matplotlib writes six decimals and a style for every marker: shorten both
import re  # noqa: E402
out = Path(__file__).with_suffix(".svg")
svg = re.sub(r"-?\d+\.\d{3,}", lambda m: f"{float(m[0]):.1f}", out.read_text())
svg = re.sub(r' style="fill: ([^;"]*); stroke: [^;"]*"/>', r' fill="\1"/>', svg)
out.write_text(svg)
