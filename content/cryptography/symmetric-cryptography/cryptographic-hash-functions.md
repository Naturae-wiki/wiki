---
id: cryptography/symmetric-cryptography/cryptographic-hash-functions
title: Cryptographic hash functions
summary: Short fingerprints of data for which collisions are infeasible to find, and the birthday bound.
prerequisites: [cryptography/symmetric-cryptography/security-goals-and-attack-models, discrete-mathematics/combinatorics/permutations-and-combinations]
tags: [cryptography, hash-functions, integrity]
aliases: [funzioni hash crittografiche, message digest]
references:
  - title: "Computer Networks: A Systems Approach, Cryptographic Building Blocks"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/security/crypto.rst
    license: CC-BY-4.0
    note: Checked the purpose of a digest, the one-way property and the 2^64 cost of a collision for 128-bit digests.
  - title: "Cryptographic hash function"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cryptographic_hash_function
    license: CC-BY-SA-4.0
    note: Checked the three resistance properties, the Merkle-Damgård structure and the attacks on MD5 and SHA-1.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A cryptographic hash function turns a message of practically any length into a short string of fixed length, its digest. The digest works as a fingerprint: if two files have the same digest, we act as if they were the same file. This cannot be literally safe, because there are more files than digests, so some different files must share one. The point is that nobody should be able to find such a pair, even someone who tries on purpose with great computing power. That is what separates these functions from a checksum, which catches accidental errors but is easy to fool deliberately.

## What is required of the function

A hash function $H$ maps bit strings to strings of $n$ bits; SHA-256, a widely used one, has $n = 256$. The function is public and has no key, as the [principle of open design](security-goals-and-attack-models.md) asks. Three tasks should be infeasible:

- **Preimage:** given a digest $y$, find a message $m$ with $H(m) = y$.
- **Second preimage:** given a message $m$, find $m' \ne m$ with $H(m') = H(m)$.
- **Collision:** find any two messages $m \ne m'$ with $H(m) = H(m')$.

The difference between the last two is who chooses. A second preimage must match a message fixed in advance, while in a collision the attacker is free to pick both. Collisions are therefore the easier target, and resisting them is the stronger demand: anyone who can find second preimages can take any message, find a second one for it, and hold a collision. So collision resistance implies second-preimage resistance.

"Infeasible" is a statement about cost. For comparison one imagines an ideal function whose digest for each new message is drawn uniformly and independently from the $N = 2^n$ possible strings. Against it an attacker can do nothing better than try messages. Each try hits a given digest with probability $1/N$, so a preimage takes $N = 2^n$ tries on average. A real function is considered broken when some attack needs clearly less work than it would against the ideal one.

## The birthday bound

How many messages must be hashed before two of them collide? Take $q$ different messages with ideal digests. By the product rule of [counting](../../discrete-mathematics/combinatorics/permutations-and-combinations.md), there are $N(N-1)\cdots(N-q+1)$ ways to give them distinct digests, out of $N^q$ equally likely assignments. Hence

$$
P(\text{collision}) = 1 - \prod_{i=0}^{q-1}\left(1 - \frac{i}{N}\right)
$$

Two bounds make this usable. From above, each of the $q(q-1)/2$ pairs collides with probability $1/N$, and the probability that at least one of several events happens is at most the sum of their probabilities. From below, $1 - x \le e^{-x}$ turns the product into an exponential of a sum, and $0 + 1 + \dots + (q-1) = q(q-1)/2$. Together:

$$
1 - e^{-q(q-1)/2N} \;\le\; P(\text{collision}) \;\le\; \frac{q(q-1)}{2N}
$$

Setting the left side to one half gives $q \approx \sqrt{2N\ln 2} \approx 1.18\sqrt N$. The number of pairs grows as $q^2$, so collisions appear after about $\sqrt N = 2^{n/2}$ messages, not $N$. The name comes from birthdays: with $N = 365$ equally likely days, the exact formula gives $0.476$ for 22 people and $0.507$ for 23.

An $n$-bit digest therefore offers at most about $n/2$ bits of security against collisions. A 128-bit digest falls to about $2^{64}$ hash computations, which is within reach of large organisations. With 256 bits, even $q = 2^{100}$ messages leave the upper bound at $2^{200}/2^{257} = 2^{-57}$.

## A collision by hand

The bound can be tested by cutting SHA-256 down to its first 16 bits, so that $N = 65\,536$. The program hashes `msg0`, `msg1`, `msg2` and so on, remembering every digest. It then searches for a second preimage of `msg0`.

```python
import hashlib

def h16(text):
    return hashlib.sha256(text.encode()).hexdigest()[:4]

seen, i = {}, 0
while h16(f"msg{i}") not in seen:
    seen[h16(f"msg{i}")] = f"msg{i}"
    i += 1
d = h16(f"msg{i}")
print("collision:", seen[d], f"msg{i}", d)

j = 1
while h16(f"msg{j}") != h16("msg0"):
    j += 1
print("second preimage of msg0:", f"msg{j}")
```

```output
collision: msg114 msg121 9897
second preimage of msg0: msg170562
```

The collision came after 122 messages, somewhat early: the lower bound gives probability $1 - e^{-122\cdot 121/131072} \approx 0.107$ for a collision within that many. The second preimage took 170 562 tries, against an expected 65 536. Both numbers would change with other message names, but the gap between hundreds and tens of thousands is typical. The figure repeats the first experiment 2000 times.

![Probability of a collision among q digests of 16 bits. The solid curve is the exact product and reaches one half at 302 messages; the dashed curve is the upper bound q(q − 1)/2N, accurate while the probability is small; the dots are the shares of 2000 runs with truncated SHA-256 that had collided by then, which follow the exact curve up to sampling scatter.](../../../figures/cryptography/symmetric-cryptography/birthday-bound.svg)

## From a small function to long messages

SHA-256 is built with the Merkle-Damgård construction. A compression function $f$ takes a state of $n$ bits and one message block, and returns a new state. The message is padded to a whole number of blocks $m_1, \dots, m_k$, with its length written in the last one. Starting from a fixed public state $s_0$, one computes $s_i = f(s_{i-1}, m_i)$, and the digest is $s_k$.

If $f$ is collision resistant, so is $H$. Suppose two different messages have the same digest, and compare the two computations from the end.

1. If the lengths differ, the last blocks differ, because they contain the lengths. Yet $f$ gave the same output in both final steps, so those two inputs are a collision of $f$.
2. If the lengths are equal, both messages have $k$ blocks. The final outputs agree. Either the final inputs differ, which is a collision of $f$, or they agree, and then the states before them agree too and the argument repeats one step earlier. If no step ever showed a difference, all the blocks would be equal and so would the messages, against the assumption.

So a collision of $H$ always hands us a collision of $f$, and designers can concentrate on the small function. The proof says nothing about whether $f$ is good. For the functions in use, that rests on years of failed attacks, not on a theorem.

The construction also has a side effect. The digest is the complete final state, so anyone who knows $H(m)$ and the length of $m$ can go on hashing further blocks without knowing $m$. This length extension matters for [message authentication codes](message-authentication-codes.md). SHA-3 is built differently and does not have it.

## Broken functions and common mistakes

MD5 has 128-bit digests, and collisions for it can now be computed in seconds by exploiting its structure, far below the generic $2^{64}$. For SHA-1, with 160 bits, a collision was announced in 2017. Neither should be used where an attacker could profit from a collision, for example in signatures. These attacks do not find preimages, which is a separate and harder problem.

**"The digest is secret, so the input is hidden."** One-wayness protects inputs that are hard to guess. If the input is a phone number or a common word, an attacker hashes all the candidates and compares. This is why [password storage](../public-key-cryptography/password-storage.md) needs more than a plain hash.

**"A matching digest proves who sent the file."** Anyone can compute $H$. An attacker who can replace the file and the digest beside it replaces both. The digest must arrive by a trusted route, or a key must be involved.

**"A hash table's hash function will do."** Such a function only has to spread ordinary keys evenly and quickly. It has short outputs, and in general nothing prevents an opponent from constructing collisions.

## Where it leads

Hash functions let us replace a long object by a short one: signature schemes sign the digest of a document, version control systems name files by their digests, and downloads are checked against a published value. In the first case the birthday bound sets the digest length directly, since a collision would let one signature serve two documents. Adding a secret key gives message authentication codes, the next step from detecting changes to detecting forgeries.
