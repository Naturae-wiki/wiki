"""Proteins of the three complement pathways up to the C5 convertases, and where the regulators act.
Used by content/immunology/innate-immunity/complement-pathways.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/innate-immunity/complement-activation-pathways.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 470
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}">',
     f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
     f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, c=INK, anchor="start", bold=False, size=11):
    o.append(f'<text x="{x}" y="{y}"' + (f' fill="{c}"' if c != INK else "")
             + (f' text-anchor="{anchor}"' if anchor != "start" else "")
             + (' font-weight="bold"' if bold else "") + (f' font-size="{size}"' if size != 11 else "") + f'>{s}</text>')


def path(d, c=INK, w=1.6, dash="", fill="none", arrow=False):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else "")
             + (' marker-end="url(#a)"' if arrow else "") + "/>")


def box(x, y, w, h, c, op=0.1):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.5"/>')


def cell(x, y, r, c, op=0.18):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.6"/>')


def ab(x, y, c=BLUE, up=True, s=1):
    """A Y-shaped antibody; (x, y) is the foot of the stem, arms point up (or down)."""
    k = -s if up else s
    path(f"M{x} {y}V{y + 9 * k}M{x} {y + 9 * k}L{x - 7 * s} {y + 17 * k}M{x} {y + 9 * k}L{x + 7 * s} {y + 17 * k}", c, 2.2)


for x, w, c, n, s in ((10, 205, BLUE, "Classical", "antibody on a surface"), (232, 205, OCHRE, "Lectin", "microbial sugar patterns"),
                      (454, 216, GREEN, "Alternative", "C3 + water, all the time")):
    text(x + w // 2, 20, n, c, "middle", True, 14)
    text(x + w // 2, 36, s, INK, "middle")


def step(x, y, w, c, a, b="", h=40):
    box(x, y, w, h, c, 0.12)
    text(x + w // 2, y + (17 if b else 25), a, INK, "middle", True, 12)
    if b:
        text(x + w // 2, y + 32, b, INK, "middle")


def stop(x, y, s, d):
    """Regulator label with a blunt-ended red dashed line drawn by path d."""
    path(d, RED, 2, "4 3")
    text(x, y, s, RED, "start", True)


step(20, 48, 185, BLUE, "C1q, C1r, C1s", "C1r cuts C1s")
step(242, 48, 185, OCHRE, "MBL or ficolin", "with MASP-1, MASP-2")
step(464, 48, 196, GREEN, "C3(H2O) + factor B", "factor D cuts factor B")
path("M112 88V146", arrow=True)
path("M334 88V146", arrow=True)
path("M562 88V146", arrow=True)
stop(148, 121, "C1 inhibitor", "M116 117H144M116 110V124")
path("M229 117H330M330 110V124", RED, 2, "4 3")
step(20, 148, 407, INK, "C4 and C2 are cut", "C4b sticks to the surface and holds C2a")
step(464, 148, 196, GREEN, "fluid C3 convertase", "C3(H2O)Bb makes a little C3b")
path("M223 188V238", arrow=True)
path("M562 188V238", arrow=True)
step(20, 240, 407, BLUE, "C4b2a", "C3 convertase of classical and lectin pathways")
step(464, 240, 196, GREEN, "C3bBb", "+ properdin: 5 to 10 x stabler")
text(238, 209, "DAF, CR1, C4BP: take it apart", RED, "start", True)
text(238, 224, "factor I + C4BP, MCP, CR1: cut C4b", RED, "start", True)
path("M223 280V330", arrow=True)
path("M562 280V330", arrow=True)
step(130, 332, 530, INK, "C3 is cut: C3a leaves, C3b sticks", "C3b is the common product")
text(238, 311, "DAF, CR1, factor H take C3bBb apart;", RED, "start", True)
text(238, 325, "factor I + factor H, MCP, CR1 cut C3b to iC3b", RED, "start", True)
path("M476 307H555M555 300V314", RED, 2, "4 3")
path("M236 212H229M229 200V224", RED, 2)
# loop
path("M660 352H672V260H662", GREEN, 2.4, "7 3", arrow=True)
text(572, 304, "amplification", GREEN, "start", True)
text(572, 318, "loop", GREEN, "start", True)
path("M330 372V402", arrow=True)
step(130, 404, 400, INK, "C5 convertases: C4b2aC3b and C3bBbC3b", "C5a leaves; C5b + C6, C7, C8, C9: membrane attack complex")
text(538, 420, "CD59 stops", RED, "start", True)
text(538, 435, "C9 from", RED, "start", True)
text(538, 450, "joining", RED, "start", True)
text(10, 398, "Red text,", RED, "start", True)
text(10, 413, "dashed red bars:", RED, "start", True)
text(10, 428, "regulators", RED, "start", True)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
