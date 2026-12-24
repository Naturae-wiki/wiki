---
id: cryptography/public-key-cryptography/secret-sharing
title: Secret sharing
summary: Splitting a secret among people so that enough of them can rebuild it and fewer learn nothing.
prerequisites: [cryptography/symmetric-cryptography/perfect-secrecy-and-the-one-time-pad, discrete-mathematics/number-theory/finite-fields]
tags: [cryptography, finite-fields, polynomials]
aliases: [condivisione di segreti, schema di Shamir, schema a soglia]
references:
  - title: "Operations on polynomials and series"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/polynomial.md
    license: CC-BY-SA-4.0
    note: Checked Lagrange's interpolation formula over a field. The cryptographic statements are proved on the page.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A company keeps its most important key in a safe place. If one person holds it, that person may lose it or misuse it. If five people hold a copy, loss is unlikely, but there are now five people who can misuse it and five places from which it can be stolen. Secret sharing avoids the choice. The key is turned into five *shares* so that, for instance, any three of them rebuild it, while two together contain no information about it at all. Two shares may be lost and two may be stolen, and the key is still available and still secret.

Cutting the key into pieces does not do this. Someone who holds two thirds of the digits has only the last third to guess. The aim is that an incomplete set of shares leaves *all* values of the secret as likely as before, in the sense of [perfect secrecy](../symmetric-cryptography/perfect-secrecy-and-the-one-time-pad.md).

## All or nothing

Start with the case in which everybody is needed. Let the secret $s$ be a number modulo $p$. For $n$ people choose $s_1, \dots, s_{n-1}$ at random modulo $p$, uniformly and independently, and set

$$
s_n = s - s_1 - \dots - s_{n-1} \pmod p .
$$

The sum of all shares is $s$. Any $n-1$ shares are uniformly random whatever $s$ is: if the last one is missing this holds by construction, and if another, $s_j$, is missing, then $s_n$ contains the random $s_j$, which acts as a one-time pad. This **additive sharing** is simple and will be useful for computing with shares, but one lost share destroys the secret.

## Shamir's scheme

A line is determined by two points, a parabola by three, and a polynomial of degree at most $k-1$ by $k$ points with different $x$. Adi Shamir's scheme hides the secret in such a polynomial and hands out points.

Let $p$ be a prime larger than the number $n$ of people, and let the secret $s$ be an element of the field $\mathbb F_p$. For a threshold $k \le n$ the dealer chooses $a_1, \dots, a_{k-1}$ uniformly and independently from $\mathbb F_p$ and forms

$$
f(x) = s + a_1 x + a_2 x^2 + \dots + a_{k-1}x^{k-1} .
$$

Person $i$ receives the share $f(i)$, for $i = 1, \dots, n$. The numbers $i$ are public. The secret is $f(0)$, so nobody may receive the point $x = 0$. The dealer then deletes the polynomial.

## Rebuilding the secret

Let $k$ people with numbers in the set $T$ meet. Lagrange's formula gives a polynomial of degree at most $k-1$ through their points, and its value at $0$ is

$$
s = \sum_{i\in T} \lambda_i\, f(i), \qquad \lambda_i = \prod_{j\in T,\ j\ne i} \frac{-j}{i-j} .
$$

The formula is right because the product $\prod_{j \ne i}(x-j)/(i-j)$ equals $1$ at $x=i$ and $0$ at the other points of $T$, so the weighted sum passes through all given points. It gives the *same* polynomial as the dealer's because the difference of two such polynomials has degree at most $k-1$ and $k$ zeros; over a field a non-zero polynomial has no more zeros than its degree, so the difference is zero. The divisions are possible because $i - j$ is not zero modulo $p$, and that uses $p > n$ and that $p$ is prime.

## Fewer shares say nothing

**Claim.** For any $k-1$ shares and any candidate secret $s'$ there is exactly one choice of $a_1,\dots,a_{k-1}$ that produces these shares from $s'$.

*Proof.* The candidate adds the point $(0, s')$ to the $k-1$ known points. These are $k$ points with different $x$, and by the argument above exactly one polynomial of degree at most $k-1$ passes through them. Its coefficients are the required choice. $\square$

The dealer picks each choice of coefficients with probability $1/p^{k-1}$. So the probability of seeing the given shares is $1/p^{k-1}$ for every secret. By Bayes' theorem, shares that are equally likely under all secrets do not change the probability of any of them. No assumption about computing power was made. Fewer than $k-1$ shares cannot tell more than $k-1$ do, so they say nothing either.

## A worked example

Take $p = 17$, $k = 3$, $n = 5$, the secret $s = 11$, and suppose the random coefficients are $a_1 = 5$ and $a_2 = 7$. Then $f(x) = 11 + 5x + 7x^2$ modulo 17, and

| $x$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $f(x)$ before reduction | 23 | 49 | 89 | 143 | 211 |
| share | 6 | 15 | 4 | 7 | 7 |

Shares 4 and 5 coincide; this can happen and does no harm.

*People 1, 3 and 4 meet.* The weights are

$$
\lambda_1 = \frac{(-3)(-4)}{(1-3)(1-4)} = 2,\qquad
\lambda_3 = \frac{(-1)(-4)}{(3-1)(3-4)} = -2,\qquad
\lambda_4 = \frac{(-1)(-3)}{(4-1)(4-3)} = 1 ,
$$

and $2\cdot 6 - 2\cdot 4 + 1\cdot 7 = 11$. The fractions happen to be whole numbers here; in general one multiplies by the inverse modulo $p$.

*People 1 and 2 meet.* With an unknown third share $y$ of person 3 the weights are $3, -3, 1$, so $s = 3\cdot 6 - 3\cdot 15 + y = y - 27 \equiv y + 7 \pmod{17}$. Each of the 17 possible values of $y$ gives a different secret, and each secret needs one value of $y$. They have learned nothing.

![Three of the seventeen polynomials that agree with the shares of persons 1 and 2, with their values modulo 17. All pass through the two known points and reach x = 0 at different secrets: 3, 11 and 16. The line segments only connect the values belonging to one polynomial.](../../../figures/cryptography/public-key-cryptography/shamir-candidates.svg)

```python
import secrets

def share(s, k, n, p):
    a = [s] + [secrets.randbelow(p) for _ in range(k - 1)]
    return {x: sum(c * pow(x, e, p) for e, c in enumerate(a)) % p for x in range(1, n + 1)}

def rebuild(points, p):
    total = 0
    for i, y in points.items():
        num = den = 1
        for j in points:
            if j != i:
                num, den = num * -j % p, den * (i - j) % p
        total += y * num * pow(den, -1, p)
    return total % p

print(rebuild({1: 6, 3: 4, 4: 7}, 17), rebuild({1: 6, 2: 15, 5: 7}, 17))
p = 2**127 - 1
shares = share(123456789, 3, 5, p)
print(rebuild({i: shares[i] for i in (2, 4, 5)}, p))
```

```output
11 11
123456789
```

## Two useful properties

**Shares can be added.** If $f$ hides $s$ and $g$ hides $t$ with the same threshold, then $f+g$ has degree at most $k-1$ and hides $s+t$. Each person adds the two shares privately and obtains a share of the sum. Nobody sees $s$ or $t$. Multiplying shares is harder, since $f\cdot g$ has degree up to $2k-2$.

**Shares can be refreshed.** Adding the shares of a fresh random polynomial that hides $0$ gives new shares of the same secret. Shares stolen before the change do not combine with shares stolen after it. This helps against a thief who collects them slowly, provided that fewer than $k$ are stolen between two refreshes and that the old shares are really erased.

## What the scheme does not do

Each share is at least as long as the secret. This is unavoidable for perfect secrecy: given $k-1$ shares, the missing one must still be able to lead to every possible secret, so it needs at least as many possible values. For a large file one encrypts the file with a short random key and shares the key.

The scheme assumes that everyone tells the truth. A person who contributes a wrong share changes the result, and with exactly $k$ shares present nobody notices. In the example, if person 1 says 7 instead of 6, the result is 13. Extra shares help, because the points of a polynomial are a codeword of a [Reed-Solomon code](../../information-theory/channel-coding/reed-solomon-codes.md), in which errors can be found and corrected. In *verifiable* secret sharing the dealer also publishes commitments to the coefficients, so that each person can check the share received.

Finally, the secret exists in one place when it is dealt and again when it is rebuilt. If the key is to be used without ever being assembled, one needs protocols that compute directly on the shares.

## Common mistakes

**Working with ordinary integers.** Without the modulus, uniform coefficients do not exist and the shares leak. For $f(x) = s + a_1x + a_2x^2$ with whole coefficients, $f(2) - s$ is even, so the second share alone reveals whether $s$ is odd.

**Reusing coefficients.** If two secrets are shared with the same $a_i$, corresponding shares differ by exactly $s - t$. One person then learns the difference, as with a reused one-time pad.

**Forcing the last coefficient to be non-zero.** It looks harmless, but then $k-1$ people can exclude the one secret whose polynomial has a smaller degree. All coefficients must be uniform, zero included.

## Connections

The hiding argument is that of the one-time pad, and the arithmetic is that of [finite fields](../../discrete-mathematics/number-theory/finite-fields.md). Threshold signatures apply the idea to [digital signatures](digital-signatures.md), so that several devices sign together. Much of secure multiparty computation is built on the fact that shares can be added.
