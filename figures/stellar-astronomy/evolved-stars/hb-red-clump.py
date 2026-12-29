"""Schematic Hertzsprung-Russell diagram of core helium-burning low-mass stars: the horizontal
branch at nearly constant luminosity, crossed by the RR Lyrae instability strip, the red clump at
its cool end, and the red giant branch whose tip (helium flash) feeds them. The luminosity of
50 L_sun follows the RR Lyrae value quoted on the page.
Used by content/stellar-astronomy/evolved-stars/horizontal-branch-and-red-clump.md."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

d = Diagram(660, 440)
X0, Y0, W, H = 90, 370, 520, 320
t_hot, t_cool = math.log10(20000), math.log10(3500)       # temperature axis runs hot to cool
l_lo, l_hi = -0.5, 3.6                                     # log10(L/L_sun)
P = lambda T, L: (X0 + (math.log10(T) - t_hot) / (t_cool - t_hot) * W, Y0 - (math.log10(L) - l_lo) / (l_hi - l_lo) * H)
xt = [((math.log10(T) - t_hot) / (t_cool - t_hot), f"{T:,}") for T in (20000, 10000, 6000, 4000)]
yt = [((v - l_lo) / (l_hi - l_lo), s) for v, s in ((0, "1"), (1, "10"), (2, "100"), (3, "1000"))]
d.axes(X0, Y0, W, H, xt, yt, xlabel="effective temperature (K), hotter to the left", ylabel="luminosity (L_sun)")

# instability strip band (drawn first, behind)
a, b = P(7400, 1), P(6100, 1)
d.lines.insert(0, f'<rect x="{a[0]:.1f}" y="{Y0 - H}" width="{b[0] - a[0]:.1f}" height="{H}" fill="{PALE["grey"]}" stroke="none"/>')
# red giant branch
rgb = [P(4900, 3), P(4700, 10), P(4500, 40), P(4200, 300), P(3900, 2500)]
d.line(rgb, color=RED, lw=3)
d.text(*P(4150, 2800), "tip: helium flash", size=12, anchor="end")
d.line([P(3950, 2200), P(5000, 600)], color=GREY, dash="5 4", arrow=True)
# horizontal branch
hb = [P(18000, 25), P(12000, 40), P(9000, 48), P(7400, 50), P(6100, 50), P(5300, 50)]
d.line(hb, color=BLUE, lw=4)
cx, cy = P(4800, 50)
d.shapes.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="22" ry="9" fill="{PALE["red"]}" stroke="{RED}"/>')
d.text(*P(11000, 18), "horizontal branch (metal-poor)", size=13, color=BLUE)
d.text(*P(6700, 400), "RR Lyrae", size=12)
d.text(*P(6700, 270), "strip", size=12)
d.text(*P(5300, 22), "red clump", size=13, color=RED)
d.text(*P(5300, 14), "(metal-rich)", size=12, color=RED)
d.text(*P(4400, 3), "red giant branch", size=13, color=RED, anchor="start")
d.save(__file__)
