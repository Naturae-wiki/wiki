"""Kinesin: hand-over-hand stepping (left) and speed against opposing load (right).

Right: v = d k+ (r - 1) / (r + k+/k-), r = r0^(1 - F/Fs), with the parameters fitted to
Drosophila kinesin by Xie, Guo and Chen, Int. J. Mol. Sci. 20, 4911 (2019), CC BY 4.0.
Used by content/biophysics/biophysics/molecular-motors.md.
Writes a small hand-built SVG next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID = 'text-anchor="middle"'
END = 'text-anchor="end"'
BOLD = ' font-weight="bold"'
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 380" width="720" height="380" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
     'stroke-linecap="round" stroke-linejoin="round">',
     '<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
     f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, extra=""):
    o.append(f'<text x="{x}" y="{y}" {extra}>{s}</text>')


# --- left: three stages; binding sites every 8.2 nm (46 px) ---
S = 46
site = lambda n: 58 + S * n
text(180, 20, "Hand over hand", MID + BOLD)


def stage(y, a, b, label):
    """Track at height y; heads A (filled) and B (open) at (site, lift)."""
    o.append(f'<path d="M35 {y + 9}H311" stroke="{OCHRE}" stroke-width="7"/>')
    o.append('<path d="' + "".join(f"M{site(n)} {y + 7}v5" for n in range(6)) + f'" stroke="{INK}"/>')
    (na, la), (nb, lb) = a, b
    xa, xb = round(site(na)), round(site(nb))
    xm = (xa + xb) // 2
    o.append(f'<path d="M{xa} {y - 12 - la}L{xm} {y - 44}L{xb} {y - 12 - lb}M{xm} {y - 44}V{y - 60}" fill="none" stroke="{INK}" stroke-width="2"/>')
    for x, l, col, fill in ((xa, la, BLUE, BLUE), (xb, lb, RED, "white")):
        o.append(f'<circle cx="{x}" cy="{y - 6 - l}" r="10" fill="{fill}" stroke="{col}" stroke-width="2.4"/>')
    text(xa, y - 2 - la, "A", MID + ' fill="white"' + BOLD)
    text(xb, y - 2 - lb, "B", MID + f' fill="{RED}"' + BOLD)
    text(180, y + 30, label, MID)


stage(100, (1, 0), (2, 0), "1. both heads bound, A behind")
stage(200, (2.5, 16), (2, 0), "2. A lets go and swings past B")
stage(300, (3, 0), (2, 0), "3. A binds two sites further on")
o.append(f'<path d="M{site(1)} 346H{site(3) - 2}" stroke="{BLUE}" stroke-width="2" marker-end="url(#a)"/>')
text(site(1) - 8, 350, "A", END + f' fill="{BLUE}"' + BOLD)
text(site(3) + 8, 350, "16.4 nm; body 8.2 nm")
text(311, 60, "+ end", END)
o.append(f'<path d="M262 74H308" stroke="{INK}" marker-end="url(#a)"/>')

# --- right: v(F) and power ---
r0, FS, KP, KM, D = 890, 8.0, 95.0, 3.0, 8.2


def v(F):
    r = r0 ** (1 - F / FS)
    return D * KP * (r - 1) / (r + KP / KM)


X0, X1, Y0, Y1 = 430, 640, 290, 60
px = lambda F: round(X0 + F / 10 * (X1 - X0))
py = lambda s: round(Y0 - (s + 100) / 900 * (Y0 - Y1))
pw = lambda P: round(py(0) - P / 2000 * (py(0) - py(800)))
text(535, 20, "Speed and power against load", MID + BOLD)
t = "".join(f"M{px(F)} {Y0}v5" for F in range(0, 11, 2)) + "".join(f"M{X0} {py(s)}h-5" for s in range(0, 801, 200)) \
    + "".join(f"M{X1} {pw(P)}h5" for P in (0, 1000, 2000))
o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}V{Y1}{t}" fill="none" stroke="{INK}"/>')
o.append(f'<path d="M{X0} {py(0)}H{X1}" stroke="{INK}" stroke-width="0.9" stroke-dasharray="3 3"/>')
for F in range(0, 11, 2):
    text(px(F), Y0 + 19, str(F), MID)
for s in range(0, 801, 200):
    text(X0 - 9, py(s) + 4, str(s), END + f' fill="{BLUE}"')
for P in (0, 1000, 2000):
    text(X1 + 9, pw(P) + 4, str(P), f'fill="{RED}"')
text(535, 328, "opposing load (pN)", MID)
text(382, 175, "speed (nm/s)", MID + f' fill="{BLUE}" transform="rotate(-90 382 175)"')
text(694, 175, "power (pN nm/s)", MID + f' fill="{RED}" transform="rotate(90 694 175)"')
Fs = [i / 2 for i in range(21)]
o.append('<polyline points="' + " ".join(f"{px(F)},{py(v(F))}" for F in Fs) + f'" fill="none" stroke="{BLUE}" stroke-width="2.6"/>')
o.append('<polyline points="' + " ".join(f"{px(F)},{pw(F * v(F))}" for F in Fs if F <= 8) + f'" fill="none" stroke="{RED}" stroke-width="2.2" stroke-dasharray="7 4"/>')
o.append(f'<circle cx="{px(FS)}" cy="{py(0)}" r="5" fill="white" stroke="{INK}" stroke-width="1.6"/>')
text(px(8) + 2, py(0) - 12, "stall", MID)
text(px(.4), py(790), "speed", f'fill="{BLUE}"')
text(px(5.2), pw(1500), "power", f'fill="{RED}"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
best = max((F * v(F), F) for F in [i / 100 for i in range(801)])
print(f"v(0)={v(0):.0f} v(4)={v(4):.0f} v(6)={v(6):.0f} v(10)={v(10):.1f} nm/s; Pmax={best[0]:.0f} at {best[1]:.1f} pN")
