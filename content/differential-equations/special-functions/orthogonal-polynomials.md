---
id: differential-equations/special-functions/orthogonal-polynomials
title: Orthogonal polynomials
summary: Families of polynomials orthogonal under a weight function, with recurrence relations and Rodrigues formulas.
prerequisites: [differential-equations/ordinary-differential-equations/sturm-liouville-problems]
tags: [orthogonal-polynomials, weight-function, recurrence]
aliases: [polinomi ortogonali]
references:
  - title: "Orthogonal polynomials"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Orthogonal_polynomials"
    license: "CC-BY-SA-4.0"
    note: "Gram–Schmidt definition, existence of the three-term recurrence, location and separation of the zeros, list of classical families."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The powers $1,x,x^2,x^3,\dots$ are a poor set of building blocks. On an interval such as $[-1,1]$ the functions $x^8$ and $x^{10}$ look almost the same, so the coefficients of a fit in powers are hard to pin down and all change when one more power is added. **Orthogonal polynomials** cure this. They are the same powers, combined so that each new polynomial is perpendicular to all the earlier ones, in the sense in which perpendicular axes are convenient for vectors. Each coefficient can then be found on its own. The families met in physics are the outcomes of this one construction for different intervals and weights, and this page is about what they all share.

## Definition

Fix an interval $(a,b)$, possibly infinite, and a **weight** $w(x)>0$ on it for which every integral $\int_a^bx^k\,w\,\dd x$ is finite. The weight says how much each region counts. For real polynomials $p$ and $q$ define the [inner product](../../algebra/linear-algebra/inner-product.md)

$$
\langle p,q\rangle=\int_a^bw(x)\,p(x)\,q(x)\,\dd x .
$$

A family $p_0,p_1,p_2,\dots$, with $p_n$ of degree exactly $n$, is **orthogonal** if

$$
\langle p_m,p_n\rangle=h_n\,\delta_{mn},\qquad h_n=\langle p_n,p_n\rangle>0,
$$

where $\delta_{mn}$ is $1$ for $m=n$ and $0$ otherwise. The variable $x$ is normally a pure number; a length has to be divided by a scale of the problem first.

**The key fact.** A polynomial of degree below $n$ is a combination of $p_0,\dots,p_{n-1}$, since these have every degree from $0$ to $n-1$. Therefore *$p_n$ is orthogonal to every polynomial of degree less than $n$*. Most of what follows is an application of this sentence.

## Construction

The Gram–Schmidt procedure builds the family from the powers. Start with $p_0=1$. Given $p_0,\dots,p_{n-1}$, take $x^n$ and subtract its projections on them:

$$
p_n=x^n-\sum_{k=0}^{n-1}\frac{\langle x^n,p_k\rangle}{h_k}\,p_k .
$$

The inner product with any earlier $p_k$ is then zero. The result is the only polynomial with leading term $x^n$ that is orthogonal to all lower degrees: the difference of two candidates would have degree below $n$ and be orthogonal to itself, hence zero. So the interval and the weight fix the family up to a constant factor for each $n$, and that factor is a matter of convention.

**Example: $w=1$ on $[-1,1]$.** Here $p_0=1$, and $p_1=x$ because $x$ is odd and already orthogonal to $1$. For the next one, $\langle x^2,1\rangle=\tfrac23$, $h_0=2$, and $\langle x^2,x\rangle=0$, so $p_2=x^2-\tfrac13$. Its norm is $h_2=\int_{-1}^1(x^4-\tfrac23x^2+\tfrac19)\,\dd x=\tfrac25-\tfrac49+\tfrac29=\tfrac8{45}$. Up to a factor these are the first three [Legendre polynomials](legendre-polynomials.md); for instance $P_2=\tfrac32p_2$.

## The three-term recurrence

Gram–Schmidt seems to need all the earlier polynomials at each step. In fact two are enough. With leading coefficients equal to one, expand $x\,p_n$, of degree $n+1$, in the family. The coefficient of $p_k$ is $\langle x\,p_n,p_k\rangle/h_k=\langle p_n,x\,p_k\rangle/h_k$, because the factor $x$ can be moved across. But $x\,p_k$ has degree $k+1$, so by the key fact this vanishes whenever $k+1<n$. Only $k=n+1,n,n-1$ survive:

$$
p_{n+1}=(x-\alpha_n)\,p_n-\beta_n\,p_{n-1},\qquad \alpha_n=\frac{\langle x\,p_n,p_n\rangle}{h_n},\qquad \beta_n=\frac{h_n}{h_{n-1}}>0 .
$$

The value of $\beta_n$ follows from $\langle p_n,x\,p_{n-1}\rangle=\langle p_n,p_n\rangle$, since $x\,p_{n-1}$ equals $p_n$ plus lower degrees. If the weight and the interval are symmetric about zero, every $\alpha_n$ vanishes. Continuing the example, $\beta_2=\tfrac8{45}\big/\tfrac23=\tfrac4{15}$, and

$$
p_3=x\left(x^2-\tfrac13\right)-\tfrac4{15}x=x^3-\tfrac35x ,
$$

which is $\tfrac25P_3$. Computers evaluate these polynomials by the recurrence, not from the explicit coefficients, which are large, alternate in sign and lose precision by cancellation.

## Zeros and Gauss quadrature

**All $n$ zeros of $p_n$ are real, simple and inside $(a,b)$.** Suppose $p_n$ changed sign at only $m<n$ points $x_1,\dots,x_m$ of the interval. Then $q=(x-x_1)\cdots(x-x_m)$ changes sign at the same points, so $p_nq$ never changes sign and $\langle p_n,q\rangle\ne0$. But $q$ has degree below $n$, which contradicts the key fact. So there are $n$ sign changes, which is all the zeros a polynomial of degree $n$ can have. Moreover the zeros of neighbouring members **interlace**: between two consecutive zeros of $p_{n+1}$ lies exactly one of $p_n$, as the figure shows.

![Left: the Legendre polynomials of degree 3 (dashed, zeros marked by squares) and 4 (solid, zeros marked by dots); between two neighbouring dots there is always one square. Right: the zeros for degrees 1 to 7, one row for each degree. Dotted lines join each zero to its two neighbours in the row below, and the area of a dot is proportional to its weight in the Gauss quadrature rule.](../../../figures/differential-equations/special-functions/orthogonal-polynomial-zeros.svg)

These zeros are the best places to sample a function. Let $x_1,\dots,x_N$ be the zeros of $p_N$, and choose weights $\lambda_i$ so that

$$
\int_a^bw(x)\,f(x)\,\dd x\approx\sum_{i=1}^N\lambda_i\,f(x_i)
$$

is exact for degrees up to $N-1$; that is always possible with $N$ points. The rule is then exact up to degree $2N-1$. To see this, divide $f$ by $p_N$, so $f=q\,p_N+r$ with $q$ and $r$ of degree at most $N-1$. The integral of $w\,q\,p_N$ is zero by the key fact, and in the sum $q\,p_N$ vanishes at every node. Both sides see only $r$, for which the rule is exact.

**Worked example.** For $w=1$ the zeros of $p_3$ are $0$ and $\pm\sqrt{3/5}=\pm0.77460$, and exactness for $1$ and $x^2$ gives the weights $\tfrac89$ and $\tfrac59$. Apply the rule to $\int_{-1}^1e^x\,\dd x=e-e^{-1}=2.350402$:

$$
\tfrac59\left(e^{0.77460}+e^{-0.77460}\right)+\tfrac89=\tfrac59(2.63061)+0.88889=2.35034 .
$$

Three evaluations give an error of $7\times10^{-5}$. Simpson's rule, also with three evaluations at $-1,0,1$, gives $2.36205$, an error of $1.2\times10^{-2}$. More on such rules is in [numerical quadrature](../../numerical-analysis/core-algorithms/numerical-quadrature.md).

## Expansions and the classical families

If $f=\sum c_np_n$, taking the inner product with $p_n$ isolates one coefficient: $c_n=\langle p_n,f\rangle/h_n$. Adding a term does not disturb the earlier ones, and the sum cut at degree $N$ is the polynomial of that degree with the smallest weighted mean square error. On a bounded interval the family is complete in the [Hilbert space](../../analysis/distributions-and-function-spaces/hilbert-spaces.md) of functions with $\int w f^2\,\dd x$ finite. On an unbounded one completeness needs a weight that decays fast enough; exponential decay suffices.

| Family | Interval | $w(x)$ | $s(x)$ | $h_n$ |
|---|---|---|---|---|
| Legendre $P_n$ | $[-1,1]$ | $1$ | $1-x^2$ | $2/(2n+1)$ |
| Chebyshev $T_n$ | $[-1,1]$ | $(1-x^2)^{-1/2}$ | $1-x^2$ | $\pi/2$ ($\pi$ for $n=0$) |
| Hermite $H_n$ | $(-\infty,\infty)$ | $e^{-x^2}$ | $1$ | $\sqrt\pi\,2^nn!$ |
| Laguerre $L_n$ | $[0,\infty)$ | $e^{-x}$ | $x$ | $1$ |

These **classical** families have more than orthogonality. Each satisfies a second-order equation of [Sturm–Liouville](../ordinary-differential-equations/sturm-liouville-problems.md) form with eigenvalue $\lambda_n$,

$$
\frac{\dd}{\dd x}\!\left(s\,w\,\frac{\dd p_n}{\dd x}\right)+\lambda_n\,w\,p_n=0,
$$

and a **Rodrigues formula** $p_n=\frac{1}{K_nw}\frac{\dd^n}{\dd x^n}(w\,s^n)$ with constants $K_n$. The function $s$ is in the table. For Hermite, for instance, $(e^{-x^2}y')'+\lambda e^{-x^2}y=0$ is $y''-2xy'+\lambda y=0$, with $\lambda_n=2n$.

## Common mistakes

- **Forgetting the weight.** The $H_n$ are not orthogonal under $\int H_mH_n\,\dd x$, which does not even converge.
- **Assuming unit norm.** Most tables use $h_n\ne1$, so the division by $h_n$ in $c_n$ is needed.
- **Mixing normalizations.** The same family appears with different constant factors, and recurrence coefficients change with them. The formulas above for $\alpha_n$ and $\beta_n$ assume leading coefficient one.
- **Believing every orthogonal family has a differential equation.** The recurrence and the properties of the zeros hold for any weight. The Rodrigues formula and the second-order equation belong to special ones.
- **Expecting accuracy for rough functions.** Gauss quadrature is powerful when $f$ is close to a polynomial. A kink or a jump makes it converge slowly.

## Connections

This page rests on the inner product and on Sturm–Liouville theory. The individual families have their own pages: [Legendre](legendre-polynomials.md) for potentials with an axis of symmetry, [Hermite](hermite-polynomials.md) for the quantum harmonic oscillator, and [Laguerre](laguerre-polynomials.md) for the hydrogen atom. [Hypergeometric functions](hypergeometric-functions.md) contain the classical families as terminating series.
