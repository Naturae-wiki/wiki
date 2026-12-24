"""Uniformly charged spheroids of equal volume and the sign of their quadrupole moment.

The prolate shape is drawn with the axis ratio c/a = 1.334 deduced on the page for erbium-167;
the oblate one has the inverse ratio. Q0 = (2/5) Z (c^2 - a^2).
Used by content/nuclear-physics/nuclear-properties/nuclear-electromagnetic-moments.md.

Run: python figures/nuclear-physics/nuclear-properties/quadrupole-shapes.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, CY, R = 640, 300, 142, 72
RATIO = 1.334
SHAPES = [(110, 1 / RATIO, "oblate", "c &lt; a", "Q₀ &lt; 0", RED, "7 4"),
          (320, 1.0, "sphere", "c = a", "Q₀ = 0", INK, "2 4"),
          (530, RATIO, "prolate", "c &gt; a", "Q₀ &gt; 0", BLUE, "")]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
for x, ratio, name, cond, q, color, dash in SHAPES:
    a = R * ratio ** (-1 / 3)       # volume a*a*c fixed at R^3
    c = a * ratio
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<ellipse cx="{x}" cy="{CY}" rx="{a:.1f}" ry="{c:.1f}" fill="{color}" fill-opacity=".12" '
               f'stroke="{color}" stroke-width="2"{d}/>')
    out.append(f'<g fill="none" stroke="{INK}"><path d="M{x} 244V32M{x - 4} 41l4 -9l4 9" stroke-width=".8"/>'
               f'<path d="M{x} {CY}h{a:.1f}M{x} {CY}v{-c:.1f}" stroke-width="2"/></g>')
    out.append(f'<text x="{x + a / 2:.1f}" y="{CY + 17}" text-anchor="middle" font-style="italic">a</text>')
    out.append(f'<text x="{x - 14}" y="{CY - c / 2 + 4:.1f}" font-style="italic">c</text>')
    out.append(f'<text x="{x + 9}" y="38" font-style="italic">z′</text>')
    out.append(f'<text x="{x}" y="264" text-anchor="middle" font-weight="bold">{name}</text>')
    out.append(f'<text x="{x}" y="284" text-anchor="middle">{cond}, {q}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
