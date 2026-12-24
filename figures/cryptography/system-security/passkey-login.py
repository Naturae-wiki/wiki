"""Message sequence of a passkey login: challenge, local unlock, signature, checks.
Used by content/cryptography/system-security/user-authentication.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, GREY, PALE

d = Diagram(760, 400)
X = {"Authenticator": 110, "Browser": 380, "Server": 650}
NOTE = {"Authenticator": "holds private key", "Browser": "knows the real origin", "Server": "holds public key"}
for n, x in X.items():
    d.box(x - 85, 12, 170, 46, f"{n}\n{NOTE[n]}", fill=PALE["blue"], size=13)
    d.line([(x, 58), (x, 390)], color=GREY, dash="4 4")
def msg(y, a, b, s):
    s_ = 1 if X[b] > X[a] else -1
    d.line([(X[a] + 4 * s_, y), (X[b] - 4 * s_, y)], arrow=True)
    d.text((X[a] + X[b]) / 2, y - 14, s, size=13)
msg(96, "Server", "Browser", "1. fresh random challenge")
msg(146, "Browser", "Authenticator", "2. site identity, hash of client data")
d.box(20, 166, 180, 44, "3. user unlocks with\nfingerprint, face or PIN", fill=PALE["ochre"], size=13)
msg(248, "Authenticator", "Browser", "4. signature, its own data")
msg(290, "Browser", "Server", "5. the same, plus client data")
d.box(555, 308, 190, 74, "6. check challenge,\norigin, site, flags\nand signature", fill=PALE["green"], size=13)
d.save(__file__)
