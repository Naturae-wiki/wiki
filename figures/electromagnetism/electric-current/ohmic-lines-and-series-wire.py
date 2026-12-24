"""Ohm's law: ohmic and non-ohmic characteristics, and the field in two metals in series.

Left: current against voltage for two resistors (5 and 10 ohm), which are straight lines through
the origin, and for an ideal diode, I = I0 (exp(V/V0) - 1) with I0 = 1 pA and V0 = 25.85 mV.
Right: potential along 1 m of copper joined to 1 m of iron, both of section 1.5 mm2, carrying
10 A. J is the same in both, so the field E = J / sigma is larger in the iron.
Used by content/electromagnetism/electric-current/ohms-law.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electric-current/ohmic-lines-and-series-wire.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def text(x, y, s, anchor="middle", color=INK, size=14, sub="", italic=False):
    """Text; an optional subscript follows a one-letter symbol (anchor start or middle)."""
    slant = ' font-style="italic"' if italic else ""
    if sub:
        x -= (0.3 * size + 3 * len(sub)) if anchor == "middle" else 0
        anchor = "start"
        out.append(f'<text x="{x + 0.66 * size:.1f}" y="{y + 4:.1f}" fill="{color}" font-size="{size - 3}">{sub}</text>')
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}"{slant}>{s}</text>')


def path(d, color=INK, width=1.5, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    extra += ' fill-opacity="0.15"' if fill != "none" else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def poly(points, **kw):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), **kw)


def write(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n")


# --- Left: characteristics, V from -1 to 1 volt and I from -0.1 to 0.2 ampere ---


def px(v):
    return 165 + 120 * v


def py(i):
    return 190 - 700 * i


path(f"M{px(-1.05):.1f} {py(0):.1f}H{px(1.1):.1f}M{px(0):.1f} {py(-0.11):.1f}V{py(0.21):.1f}", width=1)
path("".join(f"M{px(v):.1f} {py(0):.1f}v4" for v in (-1, -0.5, 0.5, 1))
     + "".join(f"M{px(0):.1f} {py(i):.1f}h-4" for i in (-0.1, 0.1, 0.2)), width=1)
for v, s in ((-1, "−1"), (-0.5, "−0.5"), (0.5, "0.5"), (1, "1")):
    text(px(v), py(0) + 18, s, size=13)
for i, s in ((0.1, "0.1"), (0.2, "0.2")):
    text(px(0) - 8, py(i) + 5, s, "end", size=13)
text(px(0) + 8, py(-0.1) + 5, "−0.1", "start", size=13)
poly([(px(-0.5), py(-0.1)), (px(1), py(0.2))], color=BLUE, width=2.2)
poly([(px(-1), py(-0.1)), (px(1), py(0.1))], color=GREEN, width=2.2, dash="8 4")
diode = [(v, 1e-12 * (exp(v / 0.02585) - 1)) for v in [-1, 0, 0.4, 0.5] + [0.55 + 0.004 * k for k in range(32)]]
poly([(px(v), py(i)) for v, i in diode if i <= 0.21], color=RED, width=2.2, dash="2 3")
text(px(1) + 5, py(0.2) + 5, "5 Ω", "start", BLUE)
text(px(1) + 5, py(0.1) + 5, "10 Ω", "start", GREEN)
text(px(0.6), py(0.21) + 2, "diode", "middle", RED)
text(165, 20, "Current (A) against voltage (V)")

# --- Right: potential along copper and iron in series ---
J = 10 / 1.5e-6                                   # A/m^2
SIGMA = {"copper": 1 / 1.68e-8, "iron": 1 / 9.70e-8}   # S/m at 20 degrees C
e_cu, e_fe = J / SIGMA["copper"], J / SIGMA["iron"]    # V/m
v0 = e_cu + e_fe                                  # total voltage over 1 m + 1 m
X0, XM, X1, YB = 400, 515, 630, 262


def vy(v):
    return YB - 185 * v / 0.8


path(f"M{X0} 60V{YB}H{X1 + 6}", width=1)
path("".join(f"M{X0} {vy(v):.1f}h-4" for v in (0, 0.2, 0.4, 0.6, 0.8)) + f"M{XM} {YB}v4M{X1} {YB}v4", width=1)
for v in (0, 0.2, 0.4, 0.6, 0.8):
    text(X0 - 8, vy(v) + 5, f"{v:g}", "end", size=13)
for x, s in ((X0, "0"), (XM, "1"), (X1, "2")):
    text(x, YB + 19, s, size=13)
path(f"M{XM} 70V{YB}", width=1, dash="4 4")
poly([(X0, vy(v0)), (XM, vy(e_fe)), (X1, vy(0))], color=RED, width=2.5)
text(XM - 8, vy(0.45), "copper", "end")
text(XM - 8, vy(0.45) + 19, f"E = {e_cu:.2f} V/m", "end", size=13)
text(XM + 42, vy(0.66), "iron", "start")
text(XM + 42, vy(0.66) + 19, f"{e_fe:.2f} V/m", "start", size=13)
text(XM, 20, "Potential (V) along two wires in series")
text(XM, YB + 40, "position (m)")
write(660, 310)
