---
id: number-theory/algebraic-number-theory/gaussian-integers
title: "Gaussian integers"
summary: "Complex numbers with integer parts, their primes, and which ordinary primes split."
prerequisites: [abstract-algebra/rings/unique-factorisation-domains, calculus/functions-and-numbers/complex-numbers]
tags: [algebraic-number-theory, gaussian-integers, primes]
aliases: [Interi di Gauss, Interi gaussiani, Primi di Gauss]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Gaussian integer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gaussian_integer"
    license: "CC-BY-SA-4.0"
    note: "Checked units, norm, Euclidean division, behaviour of primes modulo 4, factorisation of 2, open problem on primes along lines."
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "File tex/H113/ring-flavors.tex: the Gaussian integers are a Euclidean domain, by rounding the quotient."
---

Mark the points of the complex plane whose two coordinates are whole numbers. They form a square grid, and they can be added and multiplied without ever leaving it. This grid is an arithmetic of its own, with division with remainder, primes and unique factorisation. Some familiar primes stop being prime there: 5 breaks into two factors, while 7 resists. Which primes break depends on a remainder modulo 4, and the reason tells us which primes are sums of two squares.

## The norm and the units

The **Gaussian integers** are the ring
$$
\mathbb Z[i]=\{a+bi : a,b\in\mathbb Z\},\qquad i^2=-1.
$$
The **norm** of $\alpha=a+bi$ is $N(\alpha)=\alpha\bar\alpha=a^2+b^2$, the square of the [absolute value](../../calculus/functions-and-numbers/complex-numbers.md). It is a non-negative integer, it is zero for $\alpha=0$ alone, and $N(\alpha\beta)=N(\alpha)N(\beta)$. So a divisibility $\alpha\mid\beta$ in $\mathbb Z[i]$ implies $N(\alpha)\mid N(\beta)$ in $\mathbb Z$.

If $\alpha\beta=1$, then $N(\alpha)N(\beta)=1$ and $N(\alpha)=1$. The solutions of $a^2+b^2=1$ are $1,-1,i,-i$, and all four are invertible. These are the **units**. Multiplying by them turns the grid by quarter turns, so each non-zero Gaussian integer has four associates.

One consequence is used often: *if $N(\pi)$ is a prime number, then $\pi$ is irreducible.* Indeed $\pi=\alpha\beta$ gives $N(\alpha)N(\beta)$ prime, so one factor has norm $1$ and is a unit.

## Division with remainder

**Theorem.** For $\alpha,\beta\in\mathbb Z[i]$ with $\beta\neq0$ there are $\kappa,\rho\in\mathbb Z[i]$ with $\alpha=\kappa\beta+\rho$ and $N(\rho)\le\frac12N(\beta)$.

*Proof.* Write the complex number $\alpha/\beta$ as $s+ti$ with $s,t$ rational. Choose integers $m,n$ with $|s-m|\le\frac12$ and $|t-n|\le\frac12$, and put $\kappa=m+ni$, $\rho=\alpha-\kappa\beta$. Then
$$
N(\rho)=|\beta|^2\left|\frac{\alpha}{\beta}-\kappa\right|^2=N(\beta)\left((s-m)^2+(t-n)^2\right)\le\tfrac12N(\beta).\qquad\blacksquare
$$

So $\mathbb Z[i]$ is a Euclidean domain. By the [general theory](../../abstract-algebra/rings/unique-factorisation-domains.md) every ideal is principal, every irreducible is prime, and factorisation into primes is unique up to order and units. The irreducible elements are called **Gaussian primes**.

**Example: a greatest common divisor.** Take $\alpha=11+3i$ and $\beta=1+8i$. We have $\alpha/\beta=\frac{35-85i}{65}\approx0.54-1.31i$, which rounds to $1-i$. The remainder is $11+3i-(1-i)(1+8i)=2-4i$. Next, $\frac{1+8i}{2-4i}=-1.5+i$. Rounding to $-1+i$, the remainder is $1+8i-(-1+i)(2-4i)=-1+2i$. Finally $2-4i=-2(-1+2i)$. So $-1+2i$ is a greatest common divisor. Its norm $5$ divides both $N(\alpha)=130$ and $N(\beta)=65$, as it must.

We can check the result by dividing it out: $11+3i=(-1+2i)(-1-5i)$ and $1+8i=(-1+2i)(3-2i)$. The two quotients have no common factor. Indeed $3-2i$ has prime norm $13$, so it is irreducible, and it does not divide $-1-5i$, because $\frac{(-1-5i)(3+2i)}{13}=\frac{7-17i}{13}$ is not a Gaussian integer. The other associates of $-1+2i$, such as $2+i$, are equally good answers: a greatest common divisor is determined up to a unit.

## Which ordinary primes split

**Theorem.** Let $p$ be a prime number.

1. If $p=2$, then $2=-i(1+i)^2$, and $1+i$ is a Gaussian prime.
2. If $p\equiv3\pmod4$, then $p$ is a Gaussian prime.
3. If $p\equiv1\pmod4$, then $p=\pi\bar\pi$, where $\pi$ and $\bar\pi$ are Gaussian primes that are not associates.

Up to units, every Gaussian prime arises in this way.

*Proof of 1.* $(1+i)^2=2i$, and $N(1+i)=2$ is prime.

*Proof of 2.* Suppose $p=\alpha\beta$ with neither factor a unit. Then $N(\alpha)N(\beta)=p^2$ with both norms greater than $1$, so $N(\alpha)=p$ and $p=a^2+b^2$. Squares are $0$ or $1$ modulo $4$, so a sum of two squares is $0$, $1$ or $2$, and not $3$.

*Proof of 3.* We first find an integer $x$ with $x^2\equiv-1\pmod p$. Let $p=4k+1$. By [Fermat's little theorem](../../discrete-mathematics/number-theory/fermat-and-euler-theorems.md) all $4k$ non-zero residues are roots of
$$
t^{4k}-1=(t^{2k}-1)(t^{2k}+1)
$$
modulo $p$. Over the field of residues, the first factor has at most $2k$ roots. So some $c$ has $c^{2k}\equiv-1$, and $x=c^k$ works.

Now $p$ divides $x^2+1=(x+i)(x-i)$. It divides neither factor, because $\frac xp\pm\frac1pi$ is not a Gaussian integer. So $p$ is not prime in $\mathbb Z[i]$, hence not irreducible. As in part 2, $p=\alpha\beta$ with $N(\alpha)=p$. Put $\pi=\alpha$; then $\pi\bar\pi=N(\pi)=p$, and both factors are prime because their norm is.

Let $\pi=a+bi$. If $\bar\pi$ were an associate of $\pi$, then $a-bi$ would be one of $\pm(a+bi)$, $\pm(-b+ai)$. This forces $b=0$, $a=0$ or $a=\pm b$. In these cases $N(\pi)$ is a square or $2a^2$, which is not an odd prime.

*Nothing else.* A Gaussian prime $\pi$ divides $N(\pi)=\pi\bar\pi$, an integer greater than $1$. Being prime, it divides one of the prime numbers $p$ in the factorisation of that integer. By uniqueness it is an associate of one of the factors of $p$ listed above. $\blacksquare$

**Corollary (Fermat).** An odd prime is a sum of two squares if and only if it is $1$ modulo $4$; the representation is then unique up to order and signs. For uniqueness, $p=a^2+b^2=c^2+d^2$ gives $(a+bi)(a-bi)=(c+di)(c-di)$, so $c+di$ is a unit times $a\pm bi$.

![Gaussian primes with coordinates of absolute value at most 12. Squares on the axes are ordinary primes congruent to 3 modulo 4 up to a unit, circles are factors of primes congruent to 1 modulo 4, triangles are the four associates of $1+i$](../../../figures/number-theory/algebraic-number-theory/gaussian-primes.svg)

The figure has the symmetry of the square: quarter turns come from the units, and the reflection comes from conjugation.

## Factoring a Gaussian integer

To factor $\alpha$, factor its norm in $\mathbb Z$ first; it limits the candidates. Take $\alpha=7+9i$, with $N(\alpha)=49+81=130=2\cdot5\cdot13$. So $\alpha$ is a product of three primes of norms $2$, $5$ and $13$.

- Divide by $1+i$: $\frac{(7+9i)(1-i)}{2}=8+i$.
- A factor of norm $5$ is $2+i$ or $2-i$, up to units. Now $\frac{(8+i)(2-i)}5=\frac{17-6i}5$ is not a Gaussian integer, but $\frac{(8+i)(2+i)}5=3+2i$ is, so $2-i$ is the divisor.

The result is $7+9i=(1+i)(2-i)(3+2i)$. Check: $(1+i)(2-i)=3+i$, and $(3+i)(3+2i)=9-2+(6+3)i=7+9i$.

## Common mistakes

- **Assuming that a prime number is still prime.** We have $13=(3+2i)(3-2i)$. The word "prime" depends on the ring.
- **Assuming that a Gaussian prime has prime norm.** The norm of $3$ is $9$, yet $3$ is a Gaussian prime.
- **Counting associates as different factorisations.** $5=(2+i)(2-i)=(1+2i)(1-2i)$ is one factorisation, since $1+2i=i(2-i)$ and $1-2i=-i(2+i)$.
- **Expecting the same for every grid.** In $\mathbb Z[\sqrt{-5}]$ rounding can leave a remainder of norm up to $\frac14+\frac54=\frac32$ times that of the divisor. Division fails there, and so does unique factorisation.

## Where it leads

Multiplicativity of the norm extends the corollary from primes to all integers; see [sums of squares](../arithmetic/sums-of-squares.md). The existence of $x$ with $x^2\equiv-1$ is the first case of the theory of [quadratic residues](../arithmetic/quadratic-residues.md). Replacing $\mathbb Q(i)$ with other finite extensions of the rationals leads to [algebraic number fields](algebraic-number-fields.md), where primes may again split, stay prime or, like $2$ here, become a square up to a unit. Some questions about the grid itself are open: the axes contain infinitely many Gaussian primes, but it is not known whether the line of numbers $1+ki$ does.
