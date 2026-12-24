---
id: cryptography/symmetric-cryptography/pseudorandom-generators
title: Pseudorandom generators
summary: Stretching a short random seed into a long sequence, and what separates cryptographic generators from statistical ones.
prerequisites: [cryptography/symmetric-cryptography/perfect-secrecy-and-the-one-time-pad]
tags: [cryptography, randomness, stream-ciphers]
aliases: [generatori pseudocasuali, CSPRNG, cifrari a flusso]
references:
  - title: "Cryptographically secure pseudorandom number generator"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator
    license: CC-BY-SA-4.0
    note: Checked the formal definition, the next-bit test and Yao's 1982 theorem, state compromise, the limits of statistical tests and the designs named.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [one-time pad](perfect-secrecy-and-the-one-time-pad.md) needs as many random key letters as there are letters to send. A computer can follow rules, but rules do not create randomness. What it can do is take a short random value, the **seed**, and compute from it a long sequence that *looks* random. The same seed always gives the same sequence, so two people who share 128 bits can both produce the same million bits.

Everything depends on the word "looks". To whom? For a simulation it is enough that the usual statistics come out right. In cryptography the observer is an opponent who knows the algorithm, sees part of the sequence and tries to work out the rest. A sequence can satisfy the first observer completely and be worthless against the second.

## Definition

A **pseudorandom generator** is a deterministic, efficiently computable function $G$ that maps a seed of $s$ bits to an output of $n > s$ bits.

The output cannot be truly random. There are $2^n$ strings of length $n$, and $G$ reaches at most $2^s$ of them, a fraction of at most $2^{s-n}$. With $s = 128$ and $n = 256$ almost every string is unreachable. An opponent with unlimited time could try all seeds and see whether a given string is on the list. So the definition must limit the opponent's computation.

A **distinguisher** $D$ is an algorithm that reads a string of $n$ bits and answers 0 or 1. It is tested on two sources: the output $G(S)$ for a uniform secret seed $S$, and a uniform string $U$ of $n$ bits. Its advantage is

$$
\bigl|\Pr[D(G(S)) = 1] - \Pr[D(U) = 1]\bigr| .
$$

The generator is **cryptographically secure** if every distinguisher with a realistic amount of computation has a negligible advantage. (In the theory, "realistic" means polynomial time in $s$, and "negligible" means smaller than $1/p(s)$ for every polynomial $p$ once $s$ is large enough. This requires a family of generators, one for each $s$.)

A statistical test, such as counting ones, is a distinguisher. The definition includes all of them and every other efficient method, also those not yet invented. That is why passing a list of tests cannot prove security, while failing a single one disproves it.

## Unpredictability

Another natural demand is the **next-bit test**: whoever knows the first $i$ bits of the output, but not the seed, cannot efficiently guess bit $i + 1$ with a probability noticeably above $\tfrac12$.

One direction of the relation is quickly proved. If a predictor guesses right with probability $\tfrac12 + \varepsilon$, let $D$ run it on the first $i$ bits and answer 1 if the guess agrees with bit $i + 1$. On the generator $D$ answers 1 with probability $\tfrac12 + \varepsilon$. On a uniform string the next bit is independent of the guess, so the probability is exactly $\tfrac12$. The advantage is $\varepsilon$. So a secure generator passes the next-bit test. Andrew Yao proved in 1982 that the converse holds too: a generator that passes the next-bit test at every position passes every efficient test. We use this result without proof. Unpredictability and looking random are the same property.

## A generator that is easy to break

A **linear congruential generator** computes $x_{i+1} = (a x_i + c) \bmod m$ and outputs each $x_i$. Take the prime $m = 101$, with $a = 29$, $c = 7$ and the seed 5. The outputs are

$$
51,\ 72,\ 75,\ 61,\ 59,\ 1, \dots
$$

In 100 steps the sequence visits every number from 0 to 100 exactly once, except 25, which is mapped to itself. As far as frequencies are concerned it could hardly be more regular.

Eve knows the method and $m$, but neither $a$, $c$ nor the seed. She sees 51, 72, 75. Subtracting consecutive equations removes $c$:

$$
75 - 72 \equiv a\,(72 - 51) \pmod{101}, \qquad\text{so}\qquad 3 \equiv 21a .
$$

The inverse of 21 is 77, because $21 \cdot 77 = 1617 = 16 \cdot 101 + 1$. Hence $a \equiv 3 \cdot 77 = 231 \equiv 29$, and $c \equiv 72 - 29 \cdot 51 = -1407 \equiv 7$. The next output is $29 \cdot 75 + 7 = 2182 \equiv 61$, as it should be. She can also go back, since the step can be inverted: $x_i = a^{-1}(x_{i+1} - c)$ leads from 51 to the seed 5.

Larger numbers do not help. With a prime modulus of 60 digits the same few operations suffice. The weakness lies in the structure: the output reveals the state, and the parameters satisfy linear equations.

![Panel (a): from three outputs of the linear congruential generator Eve computes the parameters, the later outputs and the seed. Panel (b): a chain of hash values in which outputs and states are computed with different tags; whoever steals state 2 knows what follows, but not what came before.](../../../figures/cryptography/symmetric-cryptography/generator-states.svg)

## A better construction

A secure generator hides its state behind a function that nobody knows how to invert or predict. The one in panel (b) uses the [hash function](cryptographic-hash-functions.md) SHA-256, written $H$. From the state $s_i$ it computes two values with different tags in front:

$$
\text{output}_{i+1} = H(1, s_i), \qquad s_{i+1} = H(0, s_i),
$$

and then erases $s_i$.

```python
from hashlib import sha256

def generate(seed, blocks):
    state, out = seed, b""
    for _ in range(blocks):
        out += sha256(b"\x01" + state).digest()
        state = sha256(b"\x00" + state).digest()
    return out

stream = generate(b"seed", 3)
print(len(stream), stream[:4].hex(), stream[32:36].hex(), stream[64:68].hex())
```

```output
96 bb1ebe22 9cb8aaa0 6bb02912
```

The seed `seed` is for illustration; a real one would be 32 random bytes. The outputs do not reveal the states. If the computer is broken into and $s_2$ is stolen, the attacker can compute the future, but would have to invert $H$ to obtain the past. To recover for the future as well, a system must mix in fresh randomness from time to time.

The security rests on an assumption: that the outputs of $H$ on a secret input cannot be told from random ones. Nobody has proved this for SHA-256. In fact no generator is known to be secure without an assumption, since such a proof would imply $\text{P} \ne \text{NP}$. Some designs, such as Blum Blum Shub, are proved secure provided that a problem of number theory is hard, but they are slow. In practice one uses a block cipher applied to a counter, or the stream cipher ChaCha20.

## From generator to cipher

A **stream cipher** replaces the pad by $G(S)$: with $\oplus$ for the exclusive or, the ciphertext is $c = m \oplus G(S)$.

**Theorem.** If $G$ is secure, then in the game in which Eve chooses $m_0, m_1$ of length $n$, receives the encryption of one of them, picked at random, and must say which, no realistic Eve has more than a negligible advantage.

*Proof.* Suppose Eve is right with probability $\tfrac12 + \varepsilon$. We use her to build a distinguisher. Given a string $y$, toss a fair coin $b$, hand Eve $m_b \oplus y$, and answer 1 if she names $b$. If $y$ is uniform, this is a one-time pad. The ciphertext is independent of $b$, and she is right with probability exactly $\tfrac12$. If $y = G(S)$, she plays the real game and is right with probability $\tfrac12 + \varepsilon$. The distinguisher has advantage $|\varepsilon|$ and does little more work than Eve. As $G$ is secure, $\varepsilon$ must be negligible. $\blacksquare$

The theorem speaks of *one* message for each seed. A second message under the same stream is as harmful as reusing a pad. Real stream ciphers therefore take a second, public input, a number used only once, which selects a new stream for each message.

## Common mistakes

**Using the ordinary random function.** The default generators of many programming languages are made for simulation. Python's `random` uses the Mersenne Twister, whose complete state can be computed from 624 consecutive outputs of 32 bits. For keys and passwords Python has the module `secrets`, which asks the operating system.

**A good generator with a poor seed.** If the seed is the time of day in seconds, there are $86\,400$ possibilities. Eve tries them all in a moment. The output can never be harder to guess than the seed, however long it is.

**Believing that stretching creates randomness.** A million bits from a seed of 128 bits have at most $2^{128}$ possible values. They are useful because $2^{128}$ is too many to try.

**Testing instead of analysing.** The output of the generator of panel (b) started from the seed `seed` can be expected to pass the usual statistical tests. Yet anyone who guesses the seed knows all of it.

## Where this leads

The seed itself must come from a physical source. Operating systems collect unpredictable events, such as the timing of interrupts, and use them to seed a secure generator. The next step in symmetric cryptography is the block cipher, a keyed permutation of short blocks. Applied to the numbers 0, 1, 2, ..., it yields a pseudorandom stream, in what is called counter mode.
