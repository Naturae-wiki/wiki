---
id: number-theory/arithmetic/sums-of-squares
title: "Sums of squares"
summary: "Which integers are sums of two squares, and why four squares always suffice."
prerequisites: [number-theory/arithmetic/quadratic-residues, number-theory/arithmetic/diophantine-equations]
tags: [number-theory, squares, descent]
aliases: [Somme di quadrati, Teorema dei quattro quadrati, Teorema di Lagrange sui quattro quadrati]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Lagrange's four-square theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lagrange%27s_four-square_theorem"
    license: "CC-BY-SA-4.0"
    note: "Checked the statement, reduction to primes by Euler's identity, the residue lemma, the descent, Jacobi's count, Waring's problem."
  - title: "Gaussian integer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gaussian_integer"
    license: "CC-BY-SA-4.0"
    note: "Checked that norms are sums of two squares and that primes 1 modulo 4 split. The criterion with even exponents is proved on the page."
---

Lay out unit tiles to form squares. With 13 tiles you can make two squares, of sides 2 and 3. With 21 tiles two squares are not enough, whatever sides you try, but three are: 16, 4 and 1. With 7 tiles you need four. Two questions arise. Can we tell from the number itself whether two squares suffice? And does the number of squares needed ever grow beyond four? The first answer can be read off the prime factorisation. The second is no.

Throughout, squares are squares of integers, and $0=0^2$ is allowed.

## Products of sums

Both theorems reduce to primes, because sums of two squares are closed under multiplication, and so are sums of four. For two squares,
$$
(a^2+b^2)(c^2+d^2)=(ac-bd)^2+(ad+bc)^2,
$$
which is checked by expanding: the terms $\mp2abcd$ cancel. It says that the absolute value of a product of complex numbers is the product of the absolute values. For four squares, **Euler's identity** is
$$
(x_1^2+x_2^2+x_3^2+x_4^2)(y_1^2+y_2^2+y_3^2+y_4^2)=z_1^2+z_2^2+z_3^2+z_4^2,
$$
$$
\begin{aligned}
z_1&=x_1y_1+x_2y_2+x_3y_3+x_4y_4,&z_2&=x_1y_2-x_2y_1+x_3y_4-x_4y_3,\\
z_3&=x_1y_3-x_3y_1+x_4y_2-x_2y_4,&z_4&=x_1y_4-x_4y_1+x_2y_3-x_3y_2.
\end{aligned}
$$
Again one expands. The squares of the sixteen products $x_iy_j$ appear once each, and the mixed terms cancel. Behind it stands the multiplication of [quaternions](../../abstract-algebra/rings/quaternions.md).

## Two squares

**Theorem 1.** An integer $n\ge1$ is a sum of two squares if and only if every prime $q\equiv3\pmod4$ has an even exponent in the factorisation of $n$.

We use one fact about [quadratic residues](quadratic-residues.md): for an odd prime $p$, the congruence $x^2\equiv-1\pmod p$ has a solution exactly when $p\equiv1\pmod4$.

**Lemma.** Every prime $p\equiv1\pmod4$ is a sum of two squares.

*Proof.* Take $x$ with $x^2\equiv-1\pmod p$, and let $k$ be the integer part of $\sqrt p$. There are $(k+1)^2>p$ pairs $(u,v)$ with $0\le u,v\le k$. So two different pairs give the same residue of $u-xv$ modulo $p$. Subtracting them, we get integers $a,b$, not both zero, with $|a|,|b|\le k$ and $a\equiv xb\pmod p$. Then $a^2+b^2\equiv(x^2+1)b^2\equiv0\pmod p$. Since $p$ is not a square, $k^2<p$, and so $0<a^2+b^2<2p$. The one multiple of $p$ in this range is $p$ itself. $\blacksquare$

*Proof of Theorem 1.* Suppose the condition holds. Then $n$ is a product of factors $2=1^2+1^2$, primes $p\equiv1\pmod4$, and squares $q^2=q^2+0^2$. Each is a sum of two squares, hence so is the product (and $1=1^2+0^2$).

Conversely, let $n=a^2+b^2$ and let $q\equiv3\pmod4$ divide $n$. If $q\nmid b$, let $b'$ be an inverse of $b$ modulo $q$. Then $(ab')^2\equiv-1\pmod q$, which is impossible. So $q\mid b$, and then $q\mid a$. Hence $q^2\mid n$, and $n/q^2=(a/q)^2+(b/q)^2$ is again a sum of two squares. Repeat with $n/q^2$. The process stops when $q$ no longer divides the quotient, and it has removed an even number of factors $q$. $\blacksquare$

**Worked examples.** For $p=29$ we have $12^2=144\equiv-1$. Multiples of $12$ modulo $29$ include $12\cdot5=60\equiv2$, so $a=2$, $b=5$ and $29=4+25$.

For $n=2340=2^2\cdot3^2\cdot5\cdot13$, the prime $3$ has exponent two, so $n$ is a sum of two squares. From $5=2^2+1^2$ and $13=3^2+2^2$ the identity gives $65=(6-2)^2+(4+3)^2=4^2+7^2$. Multiplying by $6^2$, we get $2340=24^2+42^2=576+1764$. The number $21=3\cdot7$ fails the test, in agreement with the tiles.

## Four squares

**Theorem 2 (Lagrange).** Every integer $n\ge0$ is a sum of four squares.

Since $0$, $1$ and $2$ clearly are, Euler's identity reduces the theorem to odd primes $p$.

*Step 1: some multiple $mp$ with $1\le m<p$ is a sum of four squares.* Let $u$ and $v$ run over $0,1,\dots,\frac{p-1}2$. The values $u^2$ are distinct modulo $p$: if $p\mid u^2-w^2=(u-w)(u+w)$ with $u\ne w$, then $p$ divides one of the factors, but $0<|u-w|<p$ and $0<u+w<p$. For the same reason the values $-1-v^2$ are distinct. That makes two sets of $\frac{p+1}2$ residues each. Together they have $p+1$ members, more than the number of residues, so they overlap: $u^2+v^2+1\equiv0\pmod p$. Thus $u^2+v^2+1^2+0^2=mp$, and
$$
0<mp\le2\left(\frac{p-1}2\right)^2+1<p^2 .
$$

*Step 2: descent.* Let $m$ be the least positive integer such that $mp=x_1^2+x_2^2+x_3^2+x_4^2$ has a solution. By Step 1, $m<p$. We show that $m=1$.

Suppose first that $m$ is even. Then an even number of the $x_i$ are odd, so we can order them with $x_1,x_2$ of equal parity and $x_3,x_4$ of equal parity. Then
$$
\left(\tfrac{x_1+x_2}2\right)^2+\left(\tfrac{x_1-x_2}2\right)^2+\left(\tfrac{x_3+x_4}2\right)^2+\left(\tfrac{x_3-x_4}2\right)^2=\tfrac m2\,p
$$
is a sum of four integer squares, against the choice of $m$.

Suppose now that $m$ is odd and $m>1$. Choose $y_i\equiv x_i\pmod m$ with $|y_i|<\frac m2$, which is possible because $m$ is odd. Then $\sum y_i^2\equiv\sum x_i^2\equiv0\pmod m$, so $\sum y_i^2=rm$, and $rm<4\cdot\frac{m^2}4$ gives $r<m$.

If $r=0$, all $y_i$ are zero and $m$ divides every $x_i$. Then $m^2\mid mp$, so $m\mid p$, which is impossible for $1<m<p$. So $r\ge1$.

Multiply the two sums by Euler's identity: $(mp)(rm)=z_1^2+z_2^2+z_3^2+z_4^2$. Replacing $y_i$ by $x_i$ modulo $m$ gives $z_1\equiv\sum x_i^2\equiv0$, while in $z_2,z_3,z_4$ the terms cancel in pairs. So $m$ divides every $z_i$. Dividing by $m^2$,
$$
rp=\left(\tfrac{z_1}m\right)^2+\left(\tfrac{z_2}m\right)^2+\left(\tfrac{z_3}m\right)^2+\left(\tfrac{z_4}m\right)^2,\qquad 1\le r<m,
$$
again a contradiction. Hence $m=1$. $\blacksquare$

**Worked example.** From $7=2^2+1^2+1^2+1^2$ and $31=5^2+2^2+1^2+1^2$ the identity gives $z=(14,-1,-2,-4)$. Indeed $196+1+4+16=217=7\cdot31$.

## Three squares are not enough

Modulo $8$ a square is $0$, $1$ or $4$. Three such numbers never add up to $7$ modulo $8$: an odd total needs one or three odd squares. With one the total is $1$ or $5$, and with three it is $3$. So $7,15,23,31,\dots$ need four squares, and Theorem 2 cannot be improved.

![The numbers from 1 to 100, shaded by the least number of squares needed: the darker the cell, the more squares. The darkest, such as 7, 15, 23, 28, need four](../../../figures/number-theory/arithmetic/least-number-of-squares.svg)

Other numbers need four squares as well, for example $28=4\cdot7$. If $28=a^2+b^2+c^2$, then modulo $4$ all three would be even, and halving them would write $7$ as a sum of three squares.

## Common mistakes and where it leads

- **Testing the remainder of $n$ instead of its primes.** $21\equiv1\pmod4$, but it is not a sum of two squares. The remainder decides for primes, not for composite numbers.
- **Forgetting that zero is allowed.** $9=3^2+0^2$ is a sum of two squares, though not of two positive ones.
- **Multiplying sums of three squares.** No identity of this kind can exist for three: $3=1+1+1$ and $5=4+1+0$ are sums of three squares, and $15$ is not.
- **Reading the descent as a contradiction about $p$.** It contradicts only the minimality of $m$, so what it proves is $m=1$.

The lemma has a second proof through the factorisation of $p$ among the [Gaussian integers](../algebraic-number-theory/gaussian-integers.md), which also shows that the representation of a prime is unique up to order and signs. One can also count representations. Jacobi's formula says that a positive odd $n$ is a sum of four squares, with order and signs counted, in $8$ times the sum of its divisors; for $n=1$ these are the eight choices of $\pm1$ and its position. The problem itself is a [Diophantine equation](diophantine-equations.md), and its version with cubes and higher powers is called Waring's problem.
