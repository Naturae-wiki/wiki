---
id: cryptography/public-key-cryptography/digital-signatures
title: Digital signatures
summary: Proving who signed a message with a private key that anyone can check with the public one.
prerequisites: [cryptography/public-key-cryptography/rsa-cryptosystem, cryptography/symmetric-cryptography/cryptographic-hash-functions]
tags: [cryptography, public-key, authentication]
aliases: [firme digitali, firma digitale]
references:
  - title: "Computer Networks: A Systems Approach, Cryptographic Building Blocks"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/security/crypto.rst
    license: CC-BY-4.0
    note: Checked signing a digest with the private key, non-repudiation against shared-key codes, and the RSA, ElGamal and elliptic curve variants of the signature standard.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A handwritten signature is easy to recognise and also easy to copy, because it looks the same on every document. A digital signature is a number computed from the document and from a secret of the signer. Change the document and the old number no longer fits. Anyone can check it with the signer's public key, but producing it takes the private key. The checker needs no secret, which is the difference from a [message authentication code](../symmetric-cryptography/message-authentication-codes.md), where whoever can check a tag can also make one.

## What a signature scheme must do

A scheme consists of three algorithms. *Key generation* produces a private key $sk$ and a public key $pk$. *Signing* takes $sk$ and a message $m$ and returns a signature $\sigma$. *Verification* takes $pk$, $m$ and $\sigma$ and answers yes or no. Signatures made honestly must be accepted.

Security is stated as a game. The attacker receives $pk$ and may ask for signatures on any messages they choose. They win by presenting a message for which they never asked a signature, with a signature that verifies. The scheme is **unforgeable** if no attacker with realistic computing power wins with more than negligible probability. The attacker is allowed to forge on any message at all, even gibberish, since the scheme cannot know which messages someone will find meaningful.

From this follow authenticity and integrity. There is also *non-repudiation*: since only the signer has the private key, a signature can be shown to a third party as evidence. That conclusion holds as long as the key really was kept private, a question about people and devices that no formula settles.

## Signing with RSA, and why to hash

The [RSA](rsa-cryptosystem.md) operations undo each other in either order. So the owner of the private exponent $d$ can sign a number $m$ by $\sigma = m^d\bmod n$, and anyone checks that $\sigma^e\bmod n = m$. Take $n = 253$, $e = 3$, $d = 147$. The signature of 223 is $223^{147}\equiv9$, and the check is $9^3 = 729\equiv223$.

In this bare form the scheme is broken twice over.

- **Working backwards.** Pick any $\sigma$, say 42, and compute $42^3\bmod253 = 212$. The pair $(212, 42)$ verifies, and the private key was never used.
- **Multiplying.** If the owner has signed 223 as 9 and 212 as 42, then $9\cdot42 = 378\equiv125$ is a valid signature of $223\cdot212\equiv218$. Indeed $125^3\equiv218$.

Both attacks yield numbers over which the attacker has limited control, but the definition counts them as forgeries, and in some applications they do damage.

The remedy is to sign a [hash](../symmetric-cryptography/cryptographic-hash-functions.md) of the message: $\sigma = H(m)^d\bmod n$, accepted if $\sigma^e\bmod n = H(m)$. Working backwards now produces a value $\sigma^e$ for which one would have to find a message with that hash, a preimage. Multiplying produces a product of hashes, which is almost never the hash of a message the attacker can name. Hashing also lets a message of any length be signed with one exponentiation.

The hash becomes part of the security. If the attacker finds two messages with the same hash, a signature on the harmless one is valid for the other, so $H$ must resist collisions. And $H(m)$ should be spread over the full range of the modulus, not be a short number, because small numbers are often products of small primes, and signatures of those can be combined. Standard formats take care of this. One of them, PSS, also mixes in a random value and comes with a security proof based on the difficulty of inverting RSA, in a model where the hash behaves as a random function.

## Schnorr signatures

The [Diffie-Hellman](diffie-hellman-key-exchange.md) setting gives signatures too. Let $g$ have prime order $q$ modulo a prime $p$. The private key is a random $x$ with $1\le x\le q-1$, and the public key is $y = g^x\bmod p$. To sign $m$:

1. pick a fresh random number $k$ with $1\le k\le q-1$, called the nonce, and compute $r = g^k\bmod p$;
2. compute $e = H(r, m)$, read as a number modulo $q$;
3. compute $s = k+ex\bmod q$. The signature is $(r, s)$.

The verifier recomputes $e = H(r, m)$ and accepts if $g^s\equiv r\,y^e\pmod p$. An honest signature passes, because exponents of $g$ count modulo $q$ and

$$
g^s = g^{k+ex} = g^k\,(g^x)^e \equiv r\,y^e \pmod p.
$$

For an example, let $p = 47$, $g = 2$, $q = 23$, and $x = 7$, so $y = 2^7\equiv34$. With $k = 5$, $r = 2^5 = 32$. Suppose the hash gives $e = 4$, a value invented here. Then $s = 5+4\cdot7 = 33\equiv10$. The verifier finds $2^{10} = 1024\equiv37$ on one side and $32\cdot34^4\equiv32\cdot32 = 1024\equiv37$ on the other.

Why must $r$ go into the hash? If $e$ could be fixed first, a forger would pick any $s$ and solve for $r = g^sy^{-e}$. With $e = H(r, m)$ the value of $r$ must be settled before $e$ is known, and then only someone who knows $x$ is expected to find the matching $s$. The letter $e$ is the usual one for this hash value; it is unrelated to the RSA exponent.

A run with SHA-256 in place of the invented value, still in the toy group:

```python
import hashlib

p, g, q = 47, 2, 23

def H(r, m):
    return int(hashlib.sha256(f"{r}|{m}".encode()).hexdigest(), 16) % q

def sign(x, m, k):
    r = pow(g, k, p)
    return r, (k + H(r, m) * x) % q

def verify(y, m, sig):
    r, s = sig
    return pow(g, s, p) == r * pow(y, H(r, m), p) % p

x = 7
y = pow(g, x, p)
sig = sign(x, "pay 100 to Bob", k=5)
print(sig, verify(y, "pay 100 to Bob", sig), verify(y, "pay 900 to Bob", sig))
```

```output
(32, 9) True False
```

With only 23 possible values of $e$, about one altered message in 23 would be accepted by chance. Real groups have $q$ of about 256 bits.

## The nonce must never repeat

In $s = k+ex$ the nonce hides the private key as a one-time pad would. Taken alone, this equation leaves, for each candidate $x$, exactly one $k$ that fits; to tell which pair is right from $r = g^k$ or $y = g^x$ one would need a discrete logarithm. Suppose the signer uses $k = 5$ again for another message, with hash value $e' = 9$. Then $s' = 5+9\cdot7 = 68\equiv22$. An observer notices the repeated $r$ and subtracts:

$$
s-s' = (e-e')\,x \pmod q \quad\Longrightarrow\quad x = \frac{10-22}{4-9} = \frac{12}{5} \equiv 12\cdot14 = 168\equiv7 \pmod{23},
$$

where 14 is the inverse of 5. Two signatures have revealed the private key.

![Pairs of private key x and nonce k modulo 23 that fit the example signatures. Each signature alone, dots or crosses, allows one nonce for every possible key; two signatures made with the same nonce have a single pair in common, x = 7 and k = 5, and the key is exposed.](../../../figures/cryptography/public-key-cryptography/schnorr-nonce-reuse.svg)

Real nonces are therefore either drawn from a reliable random generator or derived by hashing the private key together with the message, so that a different message gives an unrelated nonce. Even partial knowledge, such as a few bits of each nonce over many signatures, can be enough to recover the key. The widely used elliptic curve scheme ECDSA has the same weakness, with a somewhat different formula for $s$. Schnorr signatures can also be used on [elliptic curves](elliptic-curve-cryptography.md), writing $sG = R+eY$ for the check.

## Common mistakes

**"Signing is encrypting with the private key."** This describes the exponentiation in RSA and nothing more. Schnorr signatures encrypt nothing, and a signature does not hide the message.

**Trusting the key that comes with the message.** A signature proves that the holder of some private key signed. Whose key it is must be established separately, usually by a certificate, which is itself a signed statement linking a name to a public key.

**Expecting freshness.** An old signed order remains valid. As with authentication codes, the signed text needs a date or a serial number to prevent replays.

**Signing something other than what is read.** The signature covers bytes. If a document can display differently on two computers, its meaning is not fixed by the signature.

## Where it leads

Software updates, electronic documents and transactions in cryptocurrencies all depend on signatures. [Certificates and Transport Layer Security](certificates-and-transport-layer-security.md) use them to authenticate web servers. The Schnorr scheme comes from an interactive proof of knowing $x$, an example of the ideas behind [zero-knowledge proofs](zero-knowledge-proofs.md). Signatures that survive quantum computers, some built from hash functions alone, belong to [post-quantum cryptography](post-quantum-cryptography.md).
