"""Three cross-sections of equal area, to scale, with their second moments."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, bare, save

A = 2 * 100 * 10 + 180 * 6
s = A**0.5
I_sq, I_re = A**2 / 12, A * 200**2 / 12
I_I = 2 * (100 * 10**3 / 12 + 1000 * 95**2) + 6 * 180**3 / 12
fig, a = plt.subplots(figsize=(7.4, 4.1))


def rect(cx, y0, w, h, c):
    a.add_patch(plt.Rectangle((cx - w / 2, y0), w, h, fc=c, ec=INK, lw=1))


rect(0, -s / 2, s, s, "#d8d2c8")
rect(150, -100, A / 200, 200, "#d8d2c8")
rect(320, 90, 100, 10, RED); rect(320, -100, 100, 10, RED); rect(320, -90, 6, 180, "#d8d2c8")
a.plot([-60, 395], [0, 0], color=BLUE, ls="-.", lw=1.2)
a.text(400, 0, "$x$", color=BLUE, va="center")
for cx, name, I in ((0, "square", I_sq), (150, "tall rectangle", I_re), (320, "I-section", I_I)):
    a.text(cx, 116, name, ha="center")
    a.text(cx, -126, rf"$I_x = {I/1e4:.0f}$ cm$^4$", ha="center")
a.annotate("", (225, -100), (225, 100), arrowprops=dict(arrowstyle="<->", color=INK, lw=1))
a.text(219, 30, "200 mm", ha="right", va="center", rotation=90)
a.set_xlim(-75, 420); a.set_ylim(-138, 132); bare(a)
save(fig)
