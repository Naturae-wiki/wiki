"""The three legs of a mail message and the DNS lookups made by the two servers.
Used by computer-networks/internet-protocols/electronic-mail."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

d = Diagram(800, 300)
nodes = [("Ada's\nprogram", "green"), ("server of\nexample.org", "ochre"),
         ("mx1.example.com\nwith mailboxes", "ochre"), ("Bo's\nprogram", "green")]
xs, W = [10, 200, 460, 680], [90, 130, 130, 110]
for (s, c), x, w in zip(nodes, xs, W):
    d.box(x, 180, w, 60, s, fill=PALE[c])
for i, (s, t) in enumerate((("1. submit", "SMTP"), ("2. transfer", "SMTP"), ("3. fetch", "IMAP"))):
    a, b = xs[i] + W[i], xs[i + 1]
    d.line([(a, 210), (b, 210)] if i < 2 else [(b, 210), (a, 210)], arrow=True)
    d.text((a + b) / 2, 254, s, size=13, bold=True); d.text((a + b) / 2, 272, t, size=13)
d.box(280, 20, 230, 46, "domain name system", fill=PALE["blue"])
d.line([(300, 180), (300, 68)], color=GREY, dash="5 4", arrow=True)
d.line([(490, 180), (490, 68)], color=GREY, dash="5 4", arrow=True)
for x, anchor, rows in ((288, "end", ("MX records of", "example.com?")),
                        (502, "start", ("SPF, DKIM and DMARC", "records of example.org?"))):
    for k, s in enumerate(rows):
        d.text(x, 112 + 20 * k, s, size=13, anchor=anchor)
d.save(__file__)
