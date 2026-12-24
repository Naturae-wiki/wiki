"""The flatness problem: how close to flat the early universe had to be.

|Omega - 1| = |k| c^2 / (a H)^2 grows as a^2 during radiation domination and as a during
matter domination. Starting from a present bound |Omega - 1| < 0.01 and running backwards
(ignoring the recent dark-energy era, which changes it by a factor of order one),
the largest allowed value is plotted against the temperature of the radiation,
T = T_0 / a with T_0 = 2.725 K. Matter-radiation equality is put at 1 + z = 3400;
changes in the number of relativistic species are ignored, so the values are good to an
order of magnitude. Marked: Planck temperature, nucleosynthesis (about 1e10 K),
last scattering (about 3000 K) and today.
Used by content/cosmology/inflation/horizon-and-flatness-problems.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/inflation/flatness-fine-tuning.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
T0, Z_EQ, BOUND_NOW = 2.725, 3400.0, 0.01
T_EQ = T0 * (1 + Z_EQ)


def bound(T):
    """Largest |Omega - 1| allowed at radiation temperature T (kelvin)."""
    if T <= T_EQ:                                   # matter era: proportional to a = T0/T
        return BOUND_NOW * T0 / T
    return BOUND_NOW * (T0 / T_EQ) * (T_EQ / T) ** 2  # radiation era: proportional to a^2


for name, T in (("nucleosynthesis", 1e10), ("Planck", 1.4e32)):
    print(f"{name}: T = {T:.1e} K, |Omega-1| < {bound(T):.1e}")

W, H = 640, 380
L, R, Tp, B = 80, 600, 25, 310
XMIN, XMAX = 0.0, 33.0      # log10 T
YMIN, YMAX = -64.0, 0.0     # log10 |Omega - 1|
sx = lambda lt: L + (R - L) * (lt - XMIN) / (XMAX - XMIN)
sy = lambda ly: B - (B - Tp) * (ly - YMIN) / (YMAX - YMIN)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


def power(e):
    return "1" if e == 0 else f"10<tspan dy=\"-6\" font-size=\"9\">{str(e).replace('-', chr(0x2212))}</tspan>"


out.append(f'<path d="M {L} {Tp} L {L} {B} L {R} {B}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
for e in range(0, 34, 8):
    out.append(f'<line x1="{sx(e):.1f}" y1="{B}" x2="{sx(e):.1f}" y2="{B + 5}" stroke="{INK}"/>')
    out.append(f'<text x="{sx(e):.1f}" y="{B + 21}" fill="{INK}" font-size="12" text-anchor="middle">{power(e)}</text>')
for e in range(-64, 1, 16):
    out.append(f'<line x1="{L - 5}" y1="{sy(e):.1f}" x2="{L}" y2="{sy(e):.1f}" stroke="{INK}"/>')
    out.append(f'<text x="{L - 16}" y="{sy(e) + 4:.1f}" fill="{INK}" font-size="12" text-anchor="end">{power(e)}</text>')
text((L + R) / 2, B + 46, "temperature of the universe (K), increasing towards the past", INK, 13)
text(22, (Tp + B) / 2, "largest allowed |\u03a9 \u2212 1|", INK, 13,
     extra=f' transform="rotate(-90 22 {(Tp + B) / 2})"')

# the bound is a straight line on log-log axes in each era, so three vertices suffice
pts = [(math.log10(T), math.log10(bound(T))) for T in (T0, T_EQ, 10 ** XMAX)]
d = " ".join(f"{'M' if i == 0 else 'L'} {sx(a):.1f} {sy(b):.1f}" for i, (a, b) in enumerate(pts))
out.append(f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
# shade the allowed region under the curve
out.append(f'<path d="{d} L {sx(pts[-1][0]):.1f} {B} L {sx(pts[0][0]):.1f} {B} Z" fill="{BLUE}" fill-opacity="0.12"/>')
text(sx(20), sy(-48), "allowed", BLUE, 12)

marks = [("today", T0, -10), ("last scattering", 3000.0, 18), ("equality", T_EQ, -10),
         ("nucleosynthesis", 1e10, -10), ("Planck", 1.4e32, -10)]
for name, T, dy in marks:
    x, y = sx(math.log10(T)), sy(math.log10(bound(T)))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{RED}"/>')
    anchor = "end" if name in ("Planck", "last scattering") else "start"
    text(x + (-8 if anchor == "end" else 8), y + dy, name, RED, 12, anchor)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
