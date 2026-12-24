"""Schematic of the male internal reproductive organs.

Figure for anatomy/urogenital-system/male-reproductive-anatomy.
Left: bladder, glands and ducts seen from behind. Right: section of a testis with
the epididymis. Schematic, not to scale; numbers 1 to 7 follow the route of sperm.
Run: python3 male-internal-organs.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 420
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, col=INK, w=1, fill="none", extra=""):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}"{extra}/>')


def ell(x, y, rx, ry, col, op=0.18, extra=""):
    out.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{col}" '
               f'fill-opacity="{op}" stroke="{col}" stroke-width="1.5"{extra}/>')


def num(x, y, n):
    out.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="{INK}"/>')
    text(x, y + 4, n)


# left panel, mirror axis x = 215
text(10, 18, "Seen from behind", "start", ' font-weight="bold"')
AX = 215
ell(AX, 112, 82, 66, BLUE)
text(AX, 88, "bladder")
ell(AX, 225, 46, 32, OCHRE, 0.25)
for s in (-1, 1):
    def m(x):
        return AX + s * x
    ell(m(52), 176, 34, 11, GREEN, 0.35, f' transform="rotate({s * -32} {m(52)} 176)"')
    if s < 0:
        path(f"M{m(118)} 372C{m(96)} 368 {m(104)} 330 {m(106)} 280L{m(112)} 120"
             f"C{m(112)} 50 {m(70)} 92 {m(42)} 122", RED, 3)
    else:
        path(f"M{m(112)} 120C{m(112)} 50 {m(70)} 92 {m(42)} 122", RED, 3)
        path(f"M{m(107)} 118l10 4", RED, 2)
    path(f"M{m(42)} 122C{m(26)} 142 {m(14)} 164 {m(10)} 194", RED, 6)
    path(f"M{m(10)} 194L{m(2)} 228", RED, 2)
    ell(m(30), 278, 8, 6, GREEN, 0.35)
    path(f"M{m(24)} 283L{m(2)} 302", GREEN, 2)
path(f"M{AX} 178V338", INK, 3, extra=' stroke-dasharray="5 3"')
path(f"M{AX - 5} 330l5 10l5 -10z", INK, 1, INK)
path("M130 266H166M264 266H300", RED, 5, extra=' stroke-opacity="0.45"')
ell(68, 350, 25, 34, OCHRE)
path("M66 312C96 306 102 330 100 346C99 362 92 376 97 372", RED, 7, extra=' stroke-opacity="0.6"')
text(68, 354, "testis")
text(4, 300, "epididymis", "start")
path("M40 304L64 312")
text(12, 200, "ductus", "start")
text(12, 215, "deferens", "start")
path("M68 206H104")
num(105, 240, 5)
text(330, 66, "duct cut here", "start")
path("M334 72L331 114")
text(318, 160, "ampulla of duct", "start")
path("M314 156L244 152")
text(318, 188, "seminal gland", "start")
path("M314 184L296 172")
text(318, 216, "ejaculatory duct", "start")
path("M314 212L224 207")
num(430, 212, 6)
text(318, 244, "prostate", "start")
path("M314 240L262 232")
text(318, 270, "pelvic floor", "start")
path("M314 266H302")
text(318, 298, "bulbourethral gland", "start")
path("M314 294L254 281")
text(234, 332, "urethra, on to the", "start")
text(234, 347, "spongy part in the penis", "start")
num(195, 332, 7)

# right panel: testis in section
text(480, 18, "Testis, cut open", "start", ' font-weight="bold"')
CX, CY, RX, RY = 560, 252, 58, 86
ell(CX, CY, RX, RY, OCHRE, 0.12, "")
HX, HY = CX + 44, CY - 6
for a in (100, 128, 154, 180, 206, 232, 260):
    ex, ey = round(CX + RX * cos(a * pi / 180)), round(CY - RY * sin(a * pi / 180))
    path(f"M{HX} {HY}L{ex} {ey}", OCHRE, 1)
for px, py in ((536, 208), (520, 232), (520, 266), (536, 296)):
    path(f"M{px - 9} {py}q4 -9 8 0t8 0t8 0", BLUE, 2)
ell(HX, HY, 7, 20, GREEN, 0.5)
path(f"M{HX} {HY - 18}Q600 190 592 156M{HX + 4} {HY - 16}Q614 190 608 160", RED, 1.5)
path("M572 160C596 146 622 158 624 186L626 300C626 328 612 342 598 344", RED, 13,
     extra=' stroke-opacity="0.45"')
path("M598 344C630 362 652 340 652 306V120", RED, 3)
path("M648 126l4 -10l4 10z", RED, 1, RED)
num(520, 249, 1)
num(HX, HY, 2)
num(601, 194, 3)
num(626, 240, 4)
num(652, 200, 5)
text(480, 372, "1 seminiferous tubules", "start", ' font-size="11"')
text(480, 387, "2 rete testis", "start", ' font-size="11"')
text(480, 402, "3 efferent ducts", "start", ' font-size="11"')
text(480, 417, "4 epididymis   5 ductus deferens", "start", ' font-size="11"')
text(476, 120, "head of", "start")
text(476, 134, "epididymis", "start")
path("M546 130L574 152")
path("M500 170L520 190")
text(440, 166, "outer capsule", "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
