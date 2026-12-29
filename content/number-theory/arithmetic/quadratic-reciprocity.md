---
id: number-theory/arithmetic/quadratic-reciprocity
title: "Quadratic reciprocity"
summary: "The law linking whether p is a square modulo q to whether q is a square modulo p, with a proof."
prerequisites: [number-theory/arithmetic/quadratic-residues]
tags: [number-theory, congruences, legendre-symbol]
aliases: [legge di reciprocità quadratica, teorema aureo, lemma di Gauss]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "File tex/alg-NT/frobenius.tex, section on quadratic reciprocity: checked the statement of the law. The proof there is a different one, by Frobenius elements."
  - title: "Quadratic residue"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Quadratic_residue"
    license: "CC-BY-SA-4.0"
    note: "Checked for which primes -1 and 2 are quadratic residues."
---

Is 7 a square modulo 11? Is 11 a square modulo 7? The two questions are about different worlds: one concerns remainders on division by 11, the other remainders on division by 7. There is no evident reason why the answers should have anything to do with each other. Yet they do. For two odd primes the answers agree, unless both primes leave remainder 3 on division by 4, and then they are opposite. This is the law of quadratic reciprocity. It turns a question about a large prime into one about a smaller number, and it can be proved by counting points in a rectangle.

## The law

For an odd prime $p$, the [Legendre symbol](quadratic-residues.md) $\left(\frac ap\right)$ is $1$ if $a$ is a non-zero square modulo $p$, $-1$ if $a$ is not a square, and $0$ if $p \mid a$.

**Theorem (quadratic reciprocity).** Let $p$ and $q$ be different odd primes. Then

$$
\left(\frac pq\right)\left(\frac qp\right) = (-1)^{\frac{p-1}2\cdot\frac{q-1}2} .
$$

The exponent is odd exactly when both $\frac{p-1}2$ and $\frac{q-1}2$ are odd, that is, when $p \equiv q \equiv 3 \pmod 4$. So $\left(\frac qp\right) = -\left(\frac pq\right)$ in that case and $\left(\frac qp\right) = \left(\frac pq\right)$ in all others.

Two supplements deal with $-1$ and with the even prime:

$$
\left(\frac{-1}p\right) = (-1)^{\frac{p-1}2}, \qquad \left(\frac 2p\right) = (-1)^{\frac{p^2-1}8} .
$$

The first follows from Euler's criterion. The second says that 2 is a square modulo $p$ when $p \equiv \pm 1 \pmod 8$ and not when $p \equiv \pm 3 \pmod 8$; it will come out of the proof below.

## First step: Gauss's lemma

Let $p$ be an odd prime, $h = \frac{p-1}2$, and $a$ an integer not divisible by $p$. For $k = 1, \dots, h$ let $r_k$ be the remainder of $ka$ on division by $p$, so $1 \le r_k \le p-1$. Let $m$ be the number of the $r_k$ that are greater than $h$.

**Gauss's lemma.** $\left(\dfrac ap\right) = (-1)^m$.

*Proof.* Put $s_k = r_k$ if $r_k \le h$ and $s_k = p - r_k$ if $r_k > h$. Then $1 \le s_k \le h$ and $s_k \equiv \pm ka$, with the minus sign in $m$ cases. The $s_k$ are all different. In fact $s_k = s_l$ would give $ka \equiv \pm la$, hence $k \equiv \pm l \pmod p$. As $k$ and $l$ lie between 1 and $h$, the sum $k + l$ lies between 2 and $p-1$ and is not divisible by $p$, so $k = l$. Therefore the $s_k$ are the numbers $1, \dots, h$ in some order. Multiplying the congruences $s_k \equiv \pm ka$,

$$
h! \equiv (-1)^m a^h\, h! \pmod p .
$$

The factor $h!$ is not divisible by $p$ and cancels, so $a^h \equiv (-1)^m$. By Euler's criterion $a^h \equiv \left(\frac ap\right)$. Two signs congruent modulo $p \ge 3$ are equal. $\square$

For $a = 7$ and $p = 11$, the remainders of $7, 14, 21, 28, 35$ are $7, 3, 10, 6, 2$. Three of them exceed 5, so $\left(\frac 7{11}\right) = (-1)^3 = -1$. The squares modulo 11 are $1, 3, 4, 5, 9$, and 7 is not among them.

## Second step: the parity of m

Let $\lfloor x\rfloor$ be the integer part of $x$, and put

$$
T = \sum_{k=1}^h \left\lfloor\frac{ka}p\right\rfloor, \qquad S = 1 + 2 + \dots + h = \frac{h(h+1)}2 = \frac{p^2-1}8 .
$$

Here $a$ is taken positive. By division with remainder $ka = p\lfloor ka/p\rfloor + r_k$. Summing over $k$,

$$
aS = pT + \sum_{k=1}^h r_k .
$$

Let $B$ be the sum of the $s_k$ over the $m$ indices with $r_k > h$. For those, $r_k = p - s_k$; for the others, $r_k = s_k$. Since all the $s_k$ add up to $S$,

$$
\sum_{k=1}^h r_k = (S - B) + (mp - B) = S + mp - 2B .
$$

Hence $(a-1)S = p(T + m) - 2B$. Now work modulo 2, where $p \equiv 1$ and signs do not matter:

$$
m \equiv T + (a-1)S \pmod 2 .
$$

There are two cases of interest.

- If $a$ is odd, then $m \equiv T$, so $\left(\frac ap\right) = (-1)^T$.
- If $a = 2$, all the $\lfloor 2k/p\rfloor$ are 0, because $2k \le p-1$. So $T = 0$, $m \equiv S$ and $\left(\frac 2p\right) = (-1)^{(p^2-1)/8}$. This is the second supplement.

To see the classes modulo 8, write $p = 8j \pm 1$, which gives $\frac{p^2-1}8 = 8j^2 \pm 2j$, even; and $p = 8j\pm 3$ gives $8j^2 \pm 6j + 1$, odd.

## Third step: counting points

Consider the points with integer coordinates $(x,y)$ such that

$$
1 \le x \le \frac{p-1}2, \qquad 1 \le y \le \frac{q-1}2 .
$$

There are $\frac{p-1}2\cdot\frac{q-1}2$ of them. The line $y = \frac qp x$ passes through none: $py = qx$ would force $p \mid x$, as $p$ and $q$ are different primes, but $0 < x < p$.

Count the points below the line. In the column $x = k$ they have $1 \le y < \frac{kq}p$. Since $k < \frac p2$, we have $\frac{kq}p < \frac q2$, so the largest such integer $y$ is at most $\frac{q-1}2$, and the top of the rectangle cuts off nothing. The column contains $\lfloor kq/p\rfloor$ points, and the total below the line is

$$
T_1 = \sum_{k=1}^{(p-1)/2}\left\lfloor\frac{kq}p\right\rfloor .
$$

Exchanging the roles of $x$ and $y$, the points above the line are $T_2 = \sum_{k=1}^{(q-1)/2}\lfloor kp/q\rfloor$. By the second step, applied to the odd numbers $q$ and $p$, $\left(\frac qp\right) = (-1)^{T_1}$ and $\left(\frac pq\right) = (-1)^{T_2}$. Therefore

$$
\left(\frac qp\right)\left(\frac pq\right) = (-1)^{T_1+T_2} = (-1)^{\frac{p-1}2\cdot\frac{q-1}2} . \qquad\square
$$

![The rectangle for p = 11 and q = 7. The line y = 7x/11 meets none of the 15 points: 7 lie below it and 8 above.](../../../figures/number-theory/arithmetic/reciprocity-lattice.svg)

For $p = 11$ and $q = 7$ the columns give $T_1 = 0+1+1+2+3 = 7$ and the rows $T_2 = 1+3+4 = 8$. So $\left(\frac 7{11}\right) = -1$ and $\left(\frac{11}7\right) = 1$. The second is right as well: $11 \equiv 4 = 2^2 \pmod 7$. Both primes are 3 modulo 4, and the answers are opposite.

## Using the law

**A numerical symbol.** Is 713 a square modulo the prime 1009? Factorise: $713 = 23\cdot 31$. As $1009 \equiv 1 \pmod 4$, both symbols can be turned over without a change of sign.

$$
\left(\frac{23}{1009}\right) = \left(\frac{1009}{23}\right) = \left(\frac{20}{23}\right) = \left(\frac{5}{23}\right) = \left(\frac{23}{5}\right) = \left(\frac 35\right) = -1,
$$

where $20 = 2^2\cdot 5$ and the square factor drops out. Similarly

$$
\left(\frac{31}{1009}\right) = \left(\frac{17}{31}\right) = \left(\frac{31}{17}\right) = \left(\frac{14}{17}\right) = \left(\frac{2}{17}\right)\left(\frac{7}{17}\right) = \left(\frac{17}7\right) = \left(\frac 37\right) = -\left(\frac 73\right) = -1 .
$$

We used $\left(\frac 2{17}\right) = 1$, as $17 \equiv 1 \pmod 8$, and the change of sign for 3 and 7. The product is $(-1)(-1) = 1$, so 713 is a square modulo 1009. A search confirms it: $210^2 = 44100 = 43\cdot 1009 + 713$.

**All primes at once.** For which primes $p > 3$ is 3 a square? If $p \equiv 1 \pmod 4$, $\left(\frac 3p\right) = \left(\frac p3\right)$, which is 1 when $p \equiv 1 \pmod 3$. If $p \equiv 3 \pmod 4$, $\left(\frac 3p\right) = -\left(\frac p3\right)$, which is 1 when $p \equiv 2 \pmod 3$. Together: exactly when $p \equiv 1$ or $11 \pmod{12}$. For instance $5^2 = 25 \equiv 3 \pmod{11}$ and $4^2 = 16 \equiv 3 \pmod{13}$, while modulo 5 and 7 there is no root. An infinite family of questions is settled by a remainder modulo 12.

For 5 the answer is simpler still. Since $5 \equiv 1 \pmod 4$, no sign ever appears, and $\left(\frac 5p\right) = \left(\frac p5\right)$ for every odd prime $p \ne 5$. So 5 is a square modulo $p$ exactly when $p$ leaves remainder 1 or 4 on division by 5. It is one modulo 11, 19, 29 and 31, for example $4^2 = 16 \equiv 5 \pmod{11}$ and $9^2 = 81 \equiv 5 \pmod{19}$, and it is not one modulo 7, 13, 17 or 23.

## Common mistakes

**Turning over a composite number.** The law as stated needs two odd primes. In the example 713 was factorised first, and the factor 2 was treated with its supplement. (There is an extension to Jacobi symbols, which avoids factorising, not proved here.)

**Forgetting the sign.** $\left(\frac 37\right)$ and $\left(\frac 73\right)$ are different: 7 is 1 modulo 3, a square, but 3 is not among the squares 1, 2, 4 modulo 7.

**Reading the law as a construction.** It decides whether a root exists and does not produce one.

## Where this leads

For an integer $a \ne 0$, the law and its supplements show that whether $x^2 - a$ splits into linear factors modulo $p$ depends, apart from finitely many primes, on $p$ modulo $4|a|$. For polynomials of higher degree such a simple rule can fail, and understanding when it survives is a theme of [algebraic number fields](../algebraic-number-theory/algebraic-number-fields.md) and of *class field theory*. Combined with [Dirichlet's theorem](../analytic-number-theory/dirichlets-theorem-on-arithmetic-progressions.md) on primes in progressions, it shows for example that 3 is a square modulo infinitely many primes and a non-square modulo infinitely many others.
