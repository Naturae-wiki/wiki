"""Upper respiratory tract in a schematic median section, and the water the air gains on the way in.

Left: nasal cavity with conchae, two of the paranasal sinuses (frontal and sphenoidal; the maxillary
and ethmoidal ones lie off the midline), pharynx in three parts, larynx. Nose to the left.
Right: absolute humidity from the Magnus formula for saturated vapour pressure and the ideal gas
law, for room air (20 C, 50%), nasopharynx (34 C, 90%) and the lungs (37 C, 100%).
Used by content/anatomy/cardiorespiratory-system/upper-respiratory-tract.md.
Run: python figures/anatomy/cardiorespiratory-system/upper-airway.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def add(s):
    out.append(s)


def text(x, y, s, anchor="start", size=12, extra=""):
    add(f'<text x="{round(x)}" y="{round(y)}" text-anchor="{anchor}" font-size="{size}"{extra}>{s}</text>')


def line(d, col=INK, w=1.2, extra=""):
    add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}"{extra}/>')


def shape(d, fill, op=0.2, stroke=INK, w=1.4):
    add(f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{w}"/>')


def save():
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" '
            f'stroke-linejoin="round" stroke-linecap="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n")


BOLD = ' font-weight="bold"'
from math import exp
W, H = 760, 450


def humidity(t, rh):
    """Water vapour in g per cubic metre at t degrees Celsius and relative humidity rh (0 to 1)."""
    p = rh * 611.2 * exp(17.62 * t / (243.12 + t))   # Pa
    return 1000 * p / (461.5 * (t + 273.15))


text(10, 18, "Median section (schematic, nose to the left)", size=13, extra=BOLD)
# head and neck outline
line("M128 40C104 60 104 92 98 108C88 130 66 160 60 178C58 190 66 196 80 198L84 212C74 218 72 226 82 232"
     "C72 238 74 248 84 252C78 266 82 284 104 290C130 296 146 304 150 330L150 432", INK, 1.6)
line("M340 40C356 120 332 200 332 260V432", INK, 1.6)
# airway: nasal cavity, pharynx, larynx, trachea
shape("M80 196L88 170Q104 128 122 118L236 108Q262 116 274 138Q300 150 306 190V336Q306 352 292 356"
      "L262 330Q256 318 244 326V432H204V330Q214 318 226 316L236 300Q246 282 262 268L258 214Q246 198 230 196Z", GREEN, 0.25, INK, 1.4)
# hard and soft palate, tongue and mouth
line("M104 202H224", OCHRE, 8)
line("M226 202Q258 204 266 244", RED, 9)
shape("M100 222Q150 206 214 214Q252 222 252 256Q236 288 208 296Q150 300 112 262Q104 250 100 222Z", RED, 0.2, INK, 1.2)
text(172, 256, "tongue", "middle", 12)
# conchae
line("M196 128Q222 122 242 134", INK, 5)
line("M150 150Q196 138 244 156", INK, 5)
line("M126 178Q184 164 246 180", INK, 5)
# sinuses
add(f'<path d="M116 98Q112 70 130 62Q140 78 130 104Z" fill="{BLUE}" fill-opacity="0.35" stroke="{BLUE}" stroke-width="1.6"/>')
add(f'<ellipse cx="293" cy="117" rx="21" ry="14" fill="{BLUE}" fill-opacity="0.35" stroke="{BLUE}" stroke-width="1.6"/>')
# oesophagus, epiglottis, folds, cricoid
shape("M286 354Q272 344 262 336V432H288V356Z", OCHRE, 0.3, INK, 1.2)
line("M230 322Q234 296 252 288", RED, 6)
line("M206 346H222M240 346H228", RED, 4)
line("M206 360H221M240 360H229", INK, 4)
add(f'<circle cx="192" cy="312" r="5" fill="{OCHRE}" stroke="{INK}"/>')
line("M200 330V366", OCHRE, 5)
line("M200 376V384M249 366V384", OCHRE, 6)
# pharynx divisions
line("M266 236H306M240 298H306", INK, 1.2, ' stroke-dasharray="4 4"')
for x, y, s, d in (
        (8, 66, "frontal sinus", "M88 64L120 78"), (8, 142, "nostril", "M36 148L78 192"),
        (358, 60, "sphenoidal sinus", "M354 58L300 108"), (358, 146, "conchae: superior,", "M354 143L242 133"),
        (358, 160, "middle and", "M354 157L246 156"), (358, 174, "inferior", "M354 171L248 180"),
        (358, 206, "nasopharynx", "M354 202L296 202"), (358, 236, "soft palate", "M354 233L268 226"),
        (358, 270, "oropharynx", "M354 266L292 268"), (358, 300, "epiglottis", "M354 297L250 292"),
        (358, 326, "laryngopharynx", "M354 322L294 322"), (358, 412, "oesophagus", "M354 408L278 408"),
        (52, 324, "hyoid bone", "M124 320L186 313"), (24, 350, "vestibular fold", "M126 346H204"),
        (24, 368, "vocal fold", "M96 364L204 360"), (24, 396, "cricoid", "M74 392L198 380"), (24, 424, "trachea", "M76 420H214")):
    text(x, y, s, size=11)
    line(d, INK, 0.9)
text(2, 246, "hard palate", size=11)
line("M50 234L106 204", INK, 0.9)
text(152, 138, "nasal cavity", "middle", 11)

# --- humidity bars ---
X0, YB, K = 536, 330, 5.2
text(510, 18, "Water in the inhaled air", size=13, extra=BOLD)
text(510, 36, "grams per cubic metre", size=11)
line(f"M{X0 - 10} {YB}H748", INK, 1.4)
vals = []
for k, (t, rh, a, b) in enumerate(((20, 0.5, "room", "20 °C, 50%"), (34, 0.9, "naso-", "34 °C, 90%"), (37, 1.0, "lungs", "37 °C, 100%"))):
    v = humidity(t, rh)
    vals.append(v)
    x = X0 + 74 * k
    add(f'<rect x="{x}" y="{YB - K * v:.0f}" width="46" height="{K * v:.0f}" fill="{BLUE}" fill-opacity="{0.25 + 0.25 * k}" stroke="{INK}"/>')
    text(x + 23, YB - K * v - 7, f"{v:.1f}", "middle", 12, BOLD)
    text(x + 23, YB + 16, a, "middle", 11)
    if k == 1:
        text(x + 23, YB + 29, "pharynx", "middle", 11)
    text(x + 23, YB + 46, b.split(", ")[0], "middle", 11)
    text(x + 23, YB + 60, b.split(", ")[1], "middle", 11)
share = (vals[1] - vals[0]) / (vals[2] - vals[0])
text(636, 414, f"by the nasopharynx: {100 * share:.0f}%", "middle", 11)
text(636, 428, "of all the water that is added", "middle", 11)
save()
