"""Four vertebrate circulation plans: single circuit (fish), double circuit with one ventricle (frog),
partly divided ventricle (turtle, lizard), and complete division (bird, mammal, crocodilian).

Used by content/zoology/comparative-physiology/circulation-in-animals.md
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

RICH, POOR, MIX = "#EBC9C0", "#C3D5E1", "#DCD0D3"
fig = Svg(660, 420, font=13)


def pipe(points, color):
    dash = "6 4" if color == BLUE else None
    if len(points) > 2:
        fig.path(points[:-1], color, 2.4, dash)
    fig.arrow(*points[-2], *points[-1], color=color, width=2.4, dash=dash)


def organ(cx, y, label):
    fig.rect(cx - 48, y, 96, 30, stroke=INK, rx=8)
    fig.text(cx, y + 20, label)


def box(x, y, w, h, fill, label):
    fig.rect(x, y, w, h, fill=fill)
    fig.text(x + w / 2, y + h / 2 + 5, label, weight="bold")


def double(cx, title, sub, lung, wall):
    fig.text(cx, 22, title, 14, weight="bold")
    fig.text(cx, 41, sub)
    organ(cx, 58, lung)
    organ(cx, 330, "body")
    box(cx - 42, 155, 40, 34, POOR, "RA")
    box(cx + 2, 155, 40, 34, RICH, "LA")
    if wall == "full":
        box(cx - 42, 193, 40, 54, POOR, "RV")
        box(cx + 2, 193, 40, 54, RICH, "LV")
    else:
        fig.rect(cx - 42, 193, 84, 54, fill=MIX)
        if wall == "part":
            fig.line(cx, 247, cx, 222, width=4)
        fig.text(cx, 214, "V", weight="bold")
    # body to right atrium; right side to lung; lung to left atrium; left side to body
    pipe([(cx - 48, 345), (cx - 72, 345), (cx - 72, 172), (cx - 42, 172)], BLUE)
    pipe([(cx - 42, 210), (cx - 58, 210), (cx - 58, 125), (cx - 20, 125), (cx - 20, 88)], BLUE)
    pipe([(cx + 48, 73), (cx + 66, 73), (cx + 66, 172), (cx + 42, 172)], RED)
    pipe([(cx + 22, 247), (cx + 22, 330)], RED)


c = 78
fig.text(c, 22, "Fish", 14, weight="bold")
fig.text(c, 41, "one circuit")
organ(c, 58, "gills")
organ(c, 330, "body")
box(c - 45, 212, 40, 35, POOR, "A")
box(c - 45, 155, 40, 40, POOR, "V")
fig.arrow(c - 25, 212, c - 25, 195, BLUE, 2.4)
pipe([(c - 25, 330), (c - 25, 247)], BLUE)
pipe([(c - 25, 155), (c - 25, 88)], BLUE)
pipe([(c + 48, 73), (c + 62, 73), (c + 62, 345), (c + 48, 345)], RED)
double(243, "Frog", "one ventricle", "lungs", "none")
double(411, "Turtle, lizard", "partly divided", "lungs", "part")
double(579, "Bird, mammal", "fully divided", "lungs", "full")
fig.line(60, 396, 100, 396, BLUE, 2.4, dash="6 4")
fig.text(108, 400, "oxygen-poor blood", anchor="start")
fig.line(260, 396, 300, 396, RED, 2.4)
fig.text(308, 400, "oxygen-rich blood", anchor="start")
fig.text(445, 400, "A atrium, V ventricle", anchor="start")
fig.save(__file__)
