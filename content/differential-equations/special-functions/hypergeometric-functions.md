---
id: differential-equations/special-functions/hypergeometric-functions
title: Hypergeometric functions
summary: A family of series solving a second-order ODE with three regular singular points, containing many special functions.
prerequisites: [differential-equations/ordinary-differential-equations/frobenius-method, differential-equations/special-functions/gamma-and-beta-functions]
tags: [hypergeometric, series, ode]
aliases: [funzioni ipergeometriche]
references:
  - title: "Hypergeometric function"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hypergeometric_function"
    license: "CC-BY-SA-4.0"
    note: "Convergence for |z| < 1, continuation beyond the disk, and Riemann's characterization by three regular singular points."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
In a geometric series each term is the one before it times a fixed number. Let that ratio depend on the position $n$ of the term, but only as a fraction of simple polynomials in $n$, and an enormous family appears: the logarithm, the arcsine, the Legendre polynomials, the elliptic integrals. Up to a simple factor and a change of variable, all of them are the *same* function with different settings of three knobs, $a$, $b$ and $c$. This is the **Gauss hypergeometric function** ${}_2F_1$. Knowing it well means proving a property once and reading it off for each special case.

## The series

For numbers $a, b, c$, with $c$ not zero or a negative integer, define

$$
{}_2F_1(a, b; c; z) = \sum_{n=0}^\infty\frac{(a)_n(b)_n}{(c)_n}\,\frac{z^n}{n!}
= 1 + \frac{ab}{c}\,z + \frac{a(a+1)\,b(b+1)}{c(c+1)}\,\frac{z^2}{2} + \dots
$$

where $(q)_n = q(q+1)\cdots(q+n-1) = \Gamma(q+n)/\Gamma(q)$, with $(q)_0 = 1$, is the **Pochhammer symbol**, a rising factorial (see the [gamma function](gamma-and-beta-functions.md)). The variable $z$ and the parameters are pure numbers, real or complex. The subscripts count two symbols above and one below. Write $t_n$ for the $n$th term. All the symbols cancel in the ratio

$$
\frac{t_{n+1}}{t_n} = \frac{(a+n)(b+n)}{(c+n)(1+n)}\,z .
$$

This is the best way to compute the series and to recognize one. As $n \to \infty$ the ratio tends to $z$, so the series converges for $|z| < 1$ and diverges for $|z| > 1$. The exception is $a$ or $b$ equal to zero or a negative integer $-N$: then a factor vanishes, and the series stops as a polynomial of degree at most $N$.

**Recognizing a series.** Consider $\sum\binom{2n}nx^n = 1 + 2x + 6x^2 + 20x^3 + \dots$ The ratio of successive terms is $\frac{(2n+2)(2n+1)}{(n+1)^2}\,x = \frac{(n + \frac12)(n+1)}{(n+1)(n+1)}\,4x$. Matching factors gives $a = \tfrac12$, $b = c = 1$ and $z = 4x$. The first line of the table of special cases, further down, then sums it to $(1 - 4x)^{-1/2}$. At $x = 0.1$ this is $1.291$, and the four terms shown already give $1.280$. The method is always the same: form the ratio, factor its numerator and denominator in $n$, and pull out the constant.

## The differential equation

The function satisfies

$$
z(1 - z)\,y'' + \left[c - (a + b + 1)z\right]y' - ab\,y = 0 .
$$

**Proof.** Insert $y = \sum c_nz^n$ and collect the coefficient of $z^n$. The terms without an extra factor $z$ contribute $(n+1)n\,c_{n+1} + c(n+1)\,c_{n+1}$. The others contribute $-\left[n(n-1) + (a+b+1)n + ab\right]c_n$, and the bracket is $n^2 + (a+b)n + ab = (n+a)(n+b)$. So

$$
(n+1)(n+c)\,c_{n+1} = (n+a)(n+b)\,c_n ,
$$

which is the ratio above. $\blacksquare$

The equation is singular where the coefficient of $y''$ vanishes, at $z = 0$ and $z = 1$, and at infinity. All three are *regular* singular points. The [Frobenius method](../ordinary-differential-equations/frobenius-method.md) finds how solutions behave there: as $z^0$ or $z^{1-c}$ near $0$, as $(1-z)^0$ or $(1-z)^{c-a-b}$ near $1$, as $z^{-a}$ or $z^{-b}$ at infinity. When $c$ is not an integer, a second solution is $z^{1-c}\,{}_2F_1(a-c+1, b-c+1; 2-c; z)$.

This is why the function is so common. *Riemann* showed that any second-order linear equation with exactly three regular singular points can be brought to this form by moving the points to $0, 1, \infty$ and taking out powers of $z$ and $1 - z$.

## Special cases

| Function | Hypergeometric form |
|---|---|
| $(1-z)^{-a}$ | ${}_2F_1(a, b; b; z)$ |
| $-\ln(1-z)/z$ | ${}_2F_1(1, 1; 2; z)$ |
| $\arcsin(z)/z$ | ${}_2F_1(\tfrac12, \tfrac12; \tfrac32; z^2)$ |
| [Legendre polynomial](legendre-polynomials.md) $P_n(x)$ | ${}_2F_1\!\left(-n, n+1; 1; \tfrac{1-x}2\right)$ |
| [elliptic integral](elliptic-integrals-and-functions.md) $K(k)$ | $\tfrac\pi2\,{}_2F_1(\tfrac12, \tfrac12; 1; k^2)$ |

For the logarithm, $(1)_n = n!$ and $(2)_n = (n+1)!$, so the coefficients are $\frac{n!\,n!}{(n+1)!\,n!} = \frac1{n+1}$. For $K$, expand $(1 - k^2\sin^2\theta)^{-1/2} = \sum\frac{(1/2)_n}{n!}k^{2n}\sin^{2n}\theta$. The average of $\sin^{2n}\theta$ over a quarter turn is $\frac{(1/2)_n}{n!}$ as well, and the two factors give the last line of the table.

**Worked example.** For $P_2$ the series has three terms:

$$
{}_2F_1(-2, 3; 1; w) = 1 - 6w + \frac{(-2)(-1)\cdot3\cdot4}{1\cdot2}\,\frac{w^2}{2} = 1 - 6w + 6w^2 .
$$

At $x = 0.2$, $w = 0.4$ and the sum is $1 - 2.4 + 0.96 = -0.44$. Directly, $P_2(0.2) = \tfrac12(3\times0.04 - 1) = -0.44$.

**A physical number.** A [pendulum](../../mechanics/oscillations/large-amplitude-pendulum.md) swinging to $60^\circ$ has period $T = T_0\;{}_2F_1(\tfrac12, \tfrac12; 1; \tfrac14)$, where $T_0$ is the period of small swings and $\tfrac14 = \sin^230^\circ$. The successive ratios are $\left(\frac{n + 1/2}{n+1}\right)^2\cdot\tfrac14$, and the terms are $1 + 0.0625 + 0.008789 + 0.001526 + \dots = 1.0732$. The real period is $7.3\,\%$ longer than the small-swing formula says.

## Euler's integral and the value at $z = 1$

For $\mathrm{Re}\,c > \mathrm{Re}\,b > 0$ there is a formula without a series:

$$
{}_2F_1(a, b; c; z) = \frac{\Gamma(c)}{\Gamma(b)\,\Gamma(c-b)}\int_0^1t^{b-1}(1-t)^{c-b-1}(1 - zt)^{-a}\,\dd t .
$$

To prove it for $|z| < 1$, expand $(1 - zt)^{-a} = \sum\frac{(a)_n}{n!}z^nt^n$ and integrate term by term. Each integral is a beta function, $B(b+n, c-b) = \frac{\Gamma(b+n)\,\Gamma(c-b)}{\Gamma(c+n)}$. With the prefactor it becomes $(b)_n/(c)_n$, and the series is recovered.

Set $z = 1$. The integrand is $t^{b-1}(1-t)^{c-a-b-1}$, again a beta function, and **Gauss's theorem** follows:

$$
{}_2F_1(a, b; c; 1) = \frac{\Gamma(c)\,\Gamma(c-a-b)}{\Gamma(c-a)\,\Gamma(c-b)}, \qquad \mathrm{Re}(c - a - b) > 0 .
$$

The restriction on $b$ used in the proof can be removed by analytic continuation; the condition on $c - a - b$ cannot, unless the series is a polynomial.

**Check.** For $a = b = 1$, $c = 3$ the coefficients are $\frac{2}{(n+1)(n+2)} = 2\left(\frac1{n+1} - \frac1{n+2}\right)$. The sum telescopes to $2$, and the theorem gives $\Gamma(3)\Gamma(1)/\Gamma(2)^2 = 2$. For the arcsine it gives $\Gamma(\tfrac32)\Gamma(\tfrac12) = \tfrac\pi2$, which is $\arcsin1$.

![(a) The function ${}_2F_1(1,1;2;z)=-\ln(1-z)/z$ (solid) with the sums of the first 5 (dashed) and 10 (dotted) terms. Inside the shaded band the sums approach the function; to the left of $z=-1$ they run away, although the function is smooth there. (b) Three members of the family: one diverges at $z=1$ (solid), one reaches the value 2 (dashed), and one is a polynomial (dotted).](../../../figures/differential-equations/special-functions/hypergeometric-series-and-continuation.svg)

Panel (b) shows the role of $c - a - b$. It is $1$ for the dashed curve, which arrives at $2$, and $0$ for the solid one, which grows like a logarithm.

## Beyond the unit disk

The series fails for $|z| > 1$, but the function does not. The integral makes sense for every $z$ except the real numbers from $1$ to infinity, and there it is the [analytic continuation](../../analysis/complex-analysis/analytic-continuation.md) of the series. Replacing $t$ by $1 - t$ turns $1 - zt$ into $(1 - z)\left(1 - \frac{z}{z-1}t\right)$, which gives **Pfaff's transformation**

$$
{}_2F_1(a, b; c; z) = (1-z)^{-a}\;{}_2F_1\!\left(a, c-b; c; \frac{z}{z-1}\right).
$$

**Example.** At $z = -3$ the partial sums of ${}_2F_1(1, 1; 2; z)$ after $3$, $5$ and $10$ terms are $2.5$, $11.95$ and $-1437$, which is useless. The transformed argument is $\frac{-3}{-4} = \frac34$, inside the disk. Ten terms of $\tfrac14\,{}_2F_1(1, 1; 2; \tfrac34)$ give $0.4579$ and twenty give $0.4620$. The exact value is $\frac{\ln4}{3} = 0.4621$.

## The confluent function

Replace $z$ by $z/b$ and let $b \to \infty$. Since $(b)_n/b^n \to 1$, the series becomes *Kummer's function*

$$
{}_1F_1(a; c; z) = \sum_{n=0}^\infty\frac{(a)_n}{(c)_n}\,\frac{z^n}{n!} .
$$

The singular point at $z = b$ has moved to infinity and merged with the one there, hence the name **confluent**. This series converges for all $z$. It contains the exponential, ${}_1F_1(a; a; z) = e^z$, the [Laguerre polynomials](laguerre-polynomials.md), $L_n(x) = {}_1F_1(-n; 1; x)$, and, with extra factors, the [Hermite polynomials](hermite-polynomials.md) and [Bessel functions](bessel-functions.md). In the hydrogen atom the condition that this series stop, so that the wave function can be normalized, is what makes the bound energies discrete.

## Common mistakes and connections

- **Using the series outside its disk.** A computer returns a number, but it means nothing. Transform first.
- **Forgetting the condition on $c$.** For $c = 0, -1, -2, \dots$ a denominator vanishes and the function is not defined, unless the series stops earlier.
- **Dropping the $n!$.** It belongs to the definition. In ${}_2F_1(1, 1; 1; z) = 1/(1-z)$ it is cancelled by one of the symbols $(1)_n$.
- **Stopping the sum too early near $|z| = 1$.** The terms there shrink slowly, so the first neglected term says little about the error.
- **Overlooking symmetry.** $a$ and $b$ may be exchanged, $a$ and $c$ may not.

The equation also appears for a quantum particle in potentials such as $-1/\cosh^2x$. The general theory of the polynomial cases is on the page about [orthogonal polynomials](orthogonal-polynomials.md).
