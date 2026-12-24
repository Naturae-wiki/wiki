"""First-order ODEs: a direction field and Newton's law of cooling.

(a) Direction field of y' + 2y = e^(-x): short segments with slope e^(-x) - 2y, and the
    solution curves y = e^(-x) + C e^(-2x) for several C. The curve through y(0) = 1 is
    the one with C = 0, y = e^(-x) (the worked example on the page).
(b) Newton's law of cooling, T' = -k (T - Ts) with k = 0.1 per minute and Ts = 20 C,
    for several starting temperatures. Every curve approaches Ts; the drink that starts
    at 90 C is at about 45.8 C after 10 minutes.
Used by content/differential-equations/ordinary-differential-equations/first-order-odes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/ordinary-differential-equations/slope-field-and-cooling.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 340
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", extra="", halo=False):
    if halo:                     # white box behind, so a label stays readable over lines
        w = 0.58 * size * len(s)
        left = {"start": x, "middle": x - w / 2, "end": x - w}[anchor]
        out.append(f'<rect x="{left - 2:.0f}" y="{y - size:.0f}" width="{w + 4:.0f}" '
                   f'height="{size + 4}" fill="white" opacity="0.85"/>')
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


def axes(x0, x1, y0, y1, xlabel, ylabel, title, xt, yt, sx, sy, xaxis_at):
    out.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="{INK}" stroke-width="1.5"/>')
    ya = sy(xaxis_at)
    out.append(f'<line x1="{x0}" y1="{ya:.1f}" x2="{x1}" y2="{ya:.1f}" stroke="{INK}" stroke-width="1.5"/>')
    for v in xt:
        out.append(f'<line x1="{sx(v):.1f}" y1="{ya:.1f}" x2="{sx(v):.1f}" y2="{ya + 5:.1f}" stroke="{INK}"/>')
        text(sx(v), y1 + 19, f"{v:g}")
    for v in yt:
        out.append(f'<line x1="{x0 - 5}" y1="{sy(v):.1f}" x2="{x0}" y2="{sy(v):.1f}" stroke="{INK}"/>')
        text(x0 - 9, sy(v) + 4, f"{v:g}", anchor="end")
    text((x0 + x1) / 2, y1 + 40, xlabel, size=13)
    xm = x0 - 40
    text(xm, (y0 + y1) / 2, ylabel, size=13, extra=f' transform="rotate(-90 {xm} {(y0 + y1) / 2})"')
    text((x0 + x1) / 2, y0 - 10, title, size=13)


def curve(f, a, b, sx, sy, colour, width=2, dash=None, n=40, clip=None):
    pts = []
    for i in range(n + 1):
        x = a + (b - a) * i / n
        y = f(x)
        if clip and not (clip[0] <= y <= clip[1]):
            if pts:
                break
            continue
        pts.append(f"{'M' if not pts else 'L'} {sx(x):.0f} {sy(y):.0f}")
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{" ".join(pts)}" fill="none" stroke="{colour}" stroke-width="{width}"{da}/>')


# (a) direction field
x0, x1, y0, y1 = 70, 330, 40, 260
XMAX, YMIN, YMAX = 3.0, -1.0, 2.0
sx = lambda v: x0 + (x1 - x0) * v / XMAX
sy = lambda v: y1 - (y1 - y0) * (v - YMIN) / (YMAX - YMIN)
axes(x0, x1, y0, y1, "x", "y", "(a) direction field of y\u2032 + 2y = e\u207b\u02e3",
     (0, 1, 2, 3), (-1, 0, 1, 2), sx, sy, 0)
kx, ky = (x1 - x0) / XMAX, (y1 - y0) / (YMAX - YMIN)   # pixels per unit
segs = []
for i in range(13):
    for j in range(11):
        x, y = 0.125 + i * 0.23, YMIN + 0.1 + j * 0.28
        m = math.exp(-x) - 2 * y
        dx, dy = kx, m * ky                                   # direction in pixels
        s = 7 / math.hypot(dx, dy)
        cx, cy = sx(x), sy(y)
        segs.append(f"M{cx - dx * s:.0f} {cy + dy * s:.0f}L{cx + dx * s:.0f} {cy - dy * s:.0f}")
out.append(f'<path d="{"".join(segs)}" stroke="#9a948e" stroke-width="1.2"/>')
for C in (-2, -1, 1, 2):
    curve(lambda x, C=C: math.exp(-x) + C * math.exp(-2 * x), 0, XMAX, sx, sy, BLUE, 1.6, "5 3",
          clip=(YMIN, YMAX))
curve(lambda x: math.exp(-x), 0, XMAX, sx, sy, RED, 2.5)
out.append(f'<circle cx="{sx(0):.1f}" cy="{sy(1):.1f}" r="4.5" fill="{RED}"/>')
text(sx(1.25), sy(1.72), "solid: y(0) = 1, y = e\u207b\u02e3", RED, 12, "start", halo=True)
text(sx(1.25), sy(1.52), "dashed: C = \u00b11, \u00b12", BLUE, 12, "start", halo=True)

# (b) cooling
x0, x1, y0, y1 = 450, 690, 40, 260
sx = lambda v: x0 + (x1 - x0) * v / 40
sy = lambda v: y1 - (y1 - y0) * v / 100
axes(x0, x1, y0, y1, "time t (min)", "temperature T (\u00b0C)", "(b) Newton's law of cooling",
     (0, 10, 20, 30, 40), (0, 20, 40, 60, 80, 100), sx, sy, 0)
TS, K = 20.0, 0.1
out.append(f'<line x1="{x0}" y1="{sy(TS):.1f}" x2="{x1}" y2="{sy(TS):.1f}" stroke="{GREEN}" '
           'stroke-width="1.5" stroke-dasharray="2 3"/>')
text(x1, sy(TS) + 15, "T = Ts = 20 \u00b0C", GREEN, 12, "end", halo=True)
for T0, colour, dash in ((90, RED, None), (60, BLUE, "6 3"), (5, OCHRE, "3 3")):
    curve(lambda t, T0=T0: TS + (T0 - TS) * math.exp(-K * t), 0, 40, sx, sy, colour, 2, dash)
    text(x0 + 6, sy(T0) + (4 if T0 > 10 else -10), f"{T0} \u00b0C", colour, 12, "start", halo=True)
T10 = TS + 70 * math.exp(-1)
out.append(f'<line x1="{sx(10):.1f}" y1="{sy(0):.1f}" x2="{sx(10):.1f}" y2="{sy(T10):.1f}" stroke="{INK}" '
           'stroke-width="1" stroke-dasharray="3 3"/>')
out.append(f'<circle cx="{sx(10):.1f}" cy="{sy(T10):.1f}" r="4.5" fill="{RED}"/>')
text(sx(10) + 8, sy(T10) - 8, f"{T10:.1f} \u00b0C at 10 min", RED, 12, "start", halo=True)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")

if __name__ == "__main__":
    print("T(10) =", T10)
