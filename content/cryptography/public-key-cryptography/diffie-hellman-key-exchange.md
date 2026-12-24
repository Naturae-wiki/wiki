---
id: cryptography/public-key-cryptography/diffie-hellman-key-exchange
title: Diffie-Hellman key exchange
summary: Agreeing on a secret over a public channel, relying on the hardness of discrete logarithms.
prerequisites: [cryptography/symmetric-cryptography/security-goals-and-attack-models, discrete-mathematics/number-theory/fermat-and-euler-theorems, algebra/group-theory/finite-groups]
tags: [cryptography, key-exchange, discrete-logarithm]
aliases: [scambio di chiavi Diffie-Hellman, protocollo Diffie-Hellman]
references:
  - title: "Computer Networks: A Systems Approach, Key Predistribution"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/security/key-distro.rst
    license: CC-BY-4.0
    note: Checked the protocol, the role of p and g, the discrete logarithm problem and the man-in-the-middle attack.
  - title: "Discrete Logarithm"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/discrete-log.md
    license: CC-BY-SA-4.0
    note: Checked the baby-step giant-step algorithm and its square-root cost.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Alice and Bob have never met, and everything they send can be read by Eve. Can they still end up with a secret that Eve does not know? It sounds impossible, since Eve sees all that passes between them. The way out, published by Diffie and Hellman in 1976, is that Eve does not see what each of them keeps at home. Each party combines a private number with the public value received from the other. The two combinations agree, and Eve, who holds both public values but neither private number, has no practical way to compute the result.

## The protocol

Work with the integers modulo a prime $p$, under multiplication. Choose an element $g$ whose powers $g^0, g^1, g^2, \dots$ run through $q$ different values and then repeat; $q$ is the order of $g$, and these values form a cyclic subgroup of order $q$, as explained for [finite groups](../../algebra/group-theory/finite-groups.md). The numbers $p$, $g$ and $q$ are public and can be shared by many users.

1. Alice picks a random $a$ with $1\le a\le q-1$, keeps it secret and sends $A = g^a \bmod p$.
2. Bob picks a random $b$ in the same range, keeps it secret and sends $B = g^b \bmod p$.
3. Alice computes $K = B^a \bmod p$ and Bob computes $K = A^b \bmod p$.

Both obtain the same value, because powers of powers multiply the exponents and multiplication commutes:

$$
B^a \equiv (g^b)^a = g^{ab} = (g^a)^b \equiv A^b \pmod p
$$

Each side does two modular exponentiations. By repeated squaring, described in [modular arithmetic](../../discrete-mathematics/number-theory/modular-arithmetic.md), one of these takes at most about $2\log_2 q$ multiplications, a few hundred to a few thousand even when the numbers have hundreds of digits.

## A complete exchange with small numbers

Take $p = 47$ and $g = 2$. Since $2^{23} \equiv 1 \pmod{47}$ and 23 is prime, the order of 2, which divides 23 and is not 1, is $q = 23$.

Alice picks $a = 7$ and sends $A = 2^7 = 128 \equiv 34$. Bob picks $b = 18$ and sends $B = 2^{18}\equiv 25$.

Alice computes $25^7$ from squares: $25^2 = 625\equiv14$ and $25^4\equiv14^2 = 196\equiv 8$. Then $25^6 \equiv 8\cdot14 = 112\equiv18$ and $25^7\equiv18\cdot25 = 450\equiv27$.

Bob computes $34^{18}$: $34^2\equiv28$, $34^4\equiv32$, $34^8\equiv37$, $34^{16}\equiv6$, and $34^{18}\equiv 6\cdot28 = 168\equiv27$.

Both hold 27, a number that was never sent.

![Left: Alice and Bob exchange 34 and 25 and both compute 27. Right: the powers of 2 modulo 47 plotted against the exponent. After the first few the values jump about without visible order, so the height of a point does not suggest its exponent.](../../../figures/cryptography/public-key-cryptography/diffie-hellman-exchange.svg)

## What Eve would have to solve

Eve knows $p, g, A, B$ and wants $g^{ab}$. This is the **computational Diffie-Hellman problem**. Multiplying $A$ and $B$ gives $g^{a+b}$, which is not the same thing. The evident route is to recover $a$ from $A = g^a$, the **discrete logarithm problem**. Whoever solves the discrete logarithm solves the Diffie-Hellman problem. Whether the converse holds in every group is not known, but for well-chosen groups no better general attack is known than computing a logarithm. That either problem is hard is an assumption, supported by decades of study and not proved.

With real numbers, logarithms are easy because the exponential grows steadily, so one can home in on the answer. Reduction modulo $p$ destroys that order, as the figure shows.

Trying all exponents costs up to $q$ steps, but there is a better method for any group. Let $m = \lceil\sqrt q\,\rceil$ and write $a = im + j$ with $0\le i, j<m$. Then $A\,(g^{-m})^i = g^j$. Tabulate the *baby steps* $g^j$, then multiply $A$ repeatedly by $g^{-m}$, the *giant steps*, until the result is in the table. At most $2m$ or so multiplications suffice, at the price of a table of $m$ entries.

In the example $m = 5$. The table holds $2^0,\dots,2^4 = 1, 2, 4, 8, 16$. The giant step multiplies by $2^{-5} = 2^{18}\equiv25$. From $A = 34$, which is not in the table, one step gives $34\cdot25 = 850\equiv4 = 2^2$. So $i = 1$, $j = 2$ and $a = 5+2 = 7$, found with one giant step.

## How large the numbers must be

Because of this square-root attack, a target of $2^{128}$ operations requires $q$ of at least about 256 bits, in any group.

Modulo a prime there are faster attacks, of the *index calculus* family. They use the fact that integers factor into small primes, something a general group does not offer. Their cost grows more slowly than any fixed positive power of $p$, though faster than any power of $\log p$. For this reason $p$ must be much longer than $q$: a prime of 2048 bits is commonly rated at roughly 112 bits of security, and one of 3072 bits at roughly 128. [Elliptic curves](elliptic-curve-cryptography.md) provide groups where no comparable shortcut is known, and so allow much shorter numbers.

The order of $g$ also matters. If it is a product of small factors, the logarithm can be found modulo each factor separately and the parts joined with the [Chinese remainder theorem](../../discrete-mathematics/number-theory/chinese-remainder-theorem.md). Raising to the power $N/r$, where $N$ is the order and $r$ a factor of it, moves the problem into a subgroup with only $r$ elements. Hence $q$ should be prime, or at least have a large prime factor. In the example $p = 2q+1$ with both prime; such a $p$ is called a safe prime.

A received value should be tested before use. Suppose that Mallory sends Alice $46\equiv-1$ in place of a proper $B$. Alice's result is $(-1)^a$, which is 1 or 46 according to the parity of $a$, and if her later messages betray which key she used, one bit of $a$ is lost. The check is $B\ne1$ and $B^q\equiv1$. Here $46^{23}\equiv-1$, so the value is refused.

## The man in the middle

All of this assumes that Eve only listens. An attacker who can replace messages defeats the bare protocol completely. Mallory picks $c = 9$, computes $2^9 = 512\equiv42$, and sends 42 to each party in place of the other's value.

Alice computes $42^7 \equiv 36$ and Bob computes $42^{18}\equiv2$. Mallory obtains both numbers, as $34^9\equiv36$ and $25^9\equiv2$. Each victim now shares a key with Mallory, who decrypts every message, reads or changes it, and encrypts it again for the other side. Neither sees anything odd.

No amount of computation helps, for nothing in the messages says who sent them. The exchange must be tied to an identity, usually with a [digital signature](digital-signatures.md) on the public values, checked with a key that the other side already trusts.

## Uses and common mistakes

**Fresh numbers for each session.** If $a$ and $b$ are chosen anew for every conversation and erased afterwards, someone who records the traffic and later steals a long-term signing key still cannot recover old session keys. This property is called *forward secrecy*. Keeping one $a$ for years gives it up.

**Using $K$ directly as a key.** $K$ is a group element, not a uniform string of bits, and its leading bits may be biased. In practice it is passed through a [hash function](../symmetric-cryptography/cryptographic-hash-functions.md), or a construction based on one, that outputs keys for encryption and authentication.

**Calling it encryption.** The protocol lets nobody choose the secret, so it cannot send a given message. It delivers a key, and [symmetric encryption](../symmetric-cryptography/block-cipher-modes-of-operation.md) does the rest.

**Forgetting its limits.** A large quantum computer running Shor's algorithm would compute discrete logarithms efficiently, on elliptic curves as well. Replacements are the topic of [post-quantum cryptography](post-quantum-cryptography.md).

The same formulas work in any finite cyclic group, which is what makes the step to elliptic curves short. The [RSA cryptosystem](rsa-cryptosystem.md) takes another road to public keys, based on factoring, and [Transport Layer Security](certificates-and-transport-layer-security.md) combines key exchange with signatures and certificates.
