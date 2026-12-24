---
id: cryptography/public-key-cryptography/elliptic-curve-cryptography
title: Elliptic curve cryptography
summary: A group of points on a curve that gives the same security as RSA with shorter keys.
prerequisites: [cryptography/public-key-cryptography/diffie-hellman-key-exchange, discrete-mathematics/number-theory/finite-fields]
tags: [cryptography, elliptic-curves, discrete-logarithm]
aliases: [crittografia ellittica, crittografia a curve ellittiche, ECC]
references:
  - title: "Elliptic-curve cryptography"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Elliptic-curve_cryptography
    license: CC-BY-SA-4.0
    note: Checked the 256-bit against 3072-bit comparison, the generic attacks, domain parameters, cofactor, weak curves, invalid curve attacks and Shor's algorithm.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [Diffie-Hellman exchange](diffie-hellman-key-exchange.md) needs only a cyclic group in which powers are easy to compute and logarithms are hard. The integers modulo a prime are one choice, with a drawback: integers can be factored into small primes, and attacks that exploit this force the prime to have thousands of bits. Elliptic curves supply a different group. Its elements are points of a curve, and its operation is a geometric construction with chords and tangents. Nothing like "a product of small primes" is known for points on a well-chosen curve, so numbers of about 256 bits suffice.

## The curve and its group law

Let $F$ be a field in which $2\ne0$ and $3\ne0$. An **elliptic curve** over $F$ is the set of solutions $(x, y)$ in $F$ of

$$
y^2 = x^3+ax+b, \qquad 4a^3+27b^2\ne0,
$$

together with one extra point $O$, the *point at infinity*. The condition on $a$ and $b$ says that the cubic has no repeated root, which guarantees a well-defined tangent at every point.

Over the real numbers the addition of points can be drawn. The line through $P$ and $Q$ meets the curve in a third point $R$. Reflect $R$ in the horizontal axis, and call the result $P+Q$. To add a point to itself, use the tangent. If the line is vertical there is no third point, and the sum is $O$. So the reflection of $(x, y)$, which is $(x, -y)$, is its negative, and $O$ plays the role of zero.

With these rules the points form a commutative group. Commutativity is clear from the picture, since $P$ and $Q$ define the same line in either order. Associativity, $(P+Q)+S = P+(Q+S)$, is true but takes real work to prove, and we use it without proof.

## From the picture to formulas

Take $P = (x_1, y_1)$ and $Q = (x_2, y_2)$ with $x_1\ne x_2$. The line is $y = y_1+\lambda(x-x_1)$ with slope $\lambda = (y_2-y_1)/(x_2-x_1)$. Substituting it in the curve equation gives

$$
x^3 - \lambda^2x^2 + \dots = 0,
$$

a cubic whose roots are the horizontal coordinates of the three intersections. The sum of the roots of a monic cubic is minus the coefficient of $x^2$, so $x_1+x_2+x_3 = \lambda^2$. The third root is therefore

$$
x_3 = \lambda^2-x_1-x_2, \qquad y_3 = \lambda(x_1-x_3)-y_1,
$$

where $y_3$ already includes the reflection. For doubling, $\lambda$ is the slope of the tangent. Differentiating both sides of the equation gives $2y\,\lambda = 3x^2+a$, so $\lambda = (3x_1^2+a)/(2y_1)$ when $y_1\ne0$. If $y_1 = 0$ the tangent is vertical and $2P = O$.

The formulas use only addition, subtraction, multiplication and division. They make sense in any field of the kind above, including the integers modulo a prime $p>3$, where no curve can be drawn. Division means multiplying by an inverse. In cryptography the field is always finite, because real numbers would bring rounding errors and would also restore the smoothness that makes logarithms easy.

## A curve with nineteen points

Take $y^2 = x^3+2x+2$ modulo 17. Here $4\cdot2^3+27\cdot2^2 = 140\equiv4\ne0$, so the curve is valid. The point $G = (5, 1)$ lies on it, since $125+10+2 = 137\equiv1$.

**Doubling.** $\lambda = (3\cdot25+2)/2 = 77/2\equiv9\cdot9 = 81\equiv13$, where 9 is the inverse of 2 and also $77\bmod17$. Then $x = 169-10 = 159\equiv6$ and $y = 13(5-6)-1 = -14\equiv3$. So $2G = (6, 3)$.

**Adding.** For $3G = 2G+G$, the slope is $\lambda = (1-3)/(5-6) = 2$, so $x = 4-6-5 = -7\equiv10$ and $y = 2(6-10)-3 = -11\equiv6$. So $3G = (10, 6)$, and indeed $6^2 = 36\equiv2$ and $1000+20+2 = 1022\equiv2$.

Continuing, $18G = (5, 16) = -G$ and $19G = O$. The point $G$ has order 19, and together with $O$ its multiples are all the points of the curve.

![Left: over the real numbers the line through P and Q meets the curve again at R, and the mirror image of R is P + Q. Right: the same equation modulo 17; the number in each circle is k for the point kG. Points k and 19 − k are mirror images in the dashed line, and otherwise the multiples show no pattern; the points 2, 3 and 7 of the example are in bold.](../../../figures/cryptography/public-key-cryptography/elliptic-curve-addition.svg)

How many points a curve has cannot be read from $p$ alone. Hasse's theorem says that the number differs from $p+1$ by at most $2\sqrt p$. For $p = 17$ that allows 10 to 26, and 19 is in the range. Efficient algorithms count the points exactly.

## Multiplication and its inverse

Written additively, "raising to a power" becomes **scalar multiplication** $kG = G+G+\dots+G$. It is computed by doubling and adding along the binary digits of $k$. For $k = 13 = 8+4+1$, three doublings give $2G, 4G, 8G$, and two additions give $8G+4G+G$. A 256-bit $k$ needs at most 255 doublings and 255 additions.

```python
P, A = 17, 2

def add(p, q):
    if p is None: return q          # None stands for the point O
    if q is None: return p
    (x1, y1), (x2, y2) = p, q
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if p == q:
        s = (3 * x1 * x1 + A) * pow(2 * y1, -1, P)
    else:
        s = (y2 - y1) * pow(x2 - x1, -1, P)
    x3 = (s * s - x1 - x2) % P
    return x3, (s * (x1 - x3) - y1) % P

def times(k, p):
    result = None
    while k:
        if k & 1: result = add(result, p)
        p, k = add(p, p), k >> 1
    return result

G = (5, 1)
alice, bob = times(3, G), times(7, G)
print(alice, bob, times(3, bob), times(7, alice), times(19, G))
```

```output
(10, 6) (0, 6) (6, 3) (6, 3) None
```

The program ends with a Diffie-Hellman exchange. Alice's private number is 3 and she sends $3G = (10, 6)$. Bob's is 7 and he sends $7G = (0, 6)$. Both compute $21G = 2G = (6, 3)$, since $19G = O$.

Finding $k$ from $G$ and $kG$ is the *elliptic curve discrete logarithm problem*. For well-chosen curves the best known classical attacks are the generic ones that work in any group, such as baby-step giant-step or Pollard's rho method, which needs little memory. They take a number of steps proportional to $\sqrt n$, where $n$ is the prime order of $G$.

## Why the keys are short

With generic attacks only, 128 bits of security require $\sqrt n\approx2^{128}$, so $n$ has about 256 bits and the field about as many. RSA needs about 3072 bits for the same level, because factoring has faster algorithms. The gap widens at higher levels: doubling the security means doubling the length of the curve, but far more than doubling an RSA modulus.

Shorter numbers mean smaller messages and faster private-key operations. The comparison is not one-sided, however. Verifying an RSA signature with a small public exponent is usually faster than verifying one on a curve. The figures also express what the best published attacks cost, not proved lower bounds.

## Choosing curves and avoiding traps

**The order.** It should be a large prime, or a large prime times a small number called the *cofactor*. Otherwise the logarithm can be solved piecewise in small subgroups. The toy curve has prime order 19.

**Special curves.** Some curves allow the logarithm to be moved into an easier group. Examples are curves over a prime field with exactly $p$ points, and curves whose order $n$ divides $p^t-1$ for a small $t$. In practice one uses published curves that have been checked for this, not home-made ones.

**Points that are not on the curve.** The addition formulas never use $b$. If a device multiplies its secret by whatever point it receives, an attacker can send a point of another curve, with a different $b$ and a small order, and learn the secret modulo that order. Repeating with other curves reveals the rest. The receiver should check the curve equation, unless the scheme is designed to be safe without it.

**Multiplication that depends on the secret.** The loop above does extra work when a bit is 1, so its running time and power use reveal bits of $k$. Real implementations perform the same sequence of operations for every key.

**Encrypting a message as a point.** Elliptic curves are normally used to agree on a key or to sign. The data themselves are encrypted symmetrically with the agreed key.

## Where it leads

Elliptic curve key exchange is common in [Transport Layer Security](certificates-and-transport-layer-security.md), and curves are the setting of many modern [digital signatures](digital-signatures.md). Short keys do not help against quantum computers: Shor's algorithm solves this logarithm too, which is one of the reasons for [post-quantum cryptography](post-quantum-cryptography.md).
