---
id: differential-equations/special-functions/gamma-and-beta-functions
title: Gamma and Beta functions
summary: Extensions of the factorial to non-integers and the related Euler integral of the first kind.
prerequisites: []
tags: [gamma-function, beta-function, factorial]
aliases: [funzioni Gamma e Beta, funzione Gamma, funzione Beta]
references:
  - title: "Gamma function"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gamma_function"
    license: "CC-BY-SA-4.0"
    note: "Half-plane of convergence, simple poles at non-positive integers, Bohr–Mollerup theorem, and the minimum 0.8856 at x = 1.4616."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The factorial $n!$ counts arrangements, so at first it makes sense only for whole numbers. Physics keeps asking for it in between: the volume of a ball in five dimensions needs the factorial of $5/2$, and the average speed of a gas molecule needs those of $1$ and $1/2$. The **gamma function** $\Gamma$ is the smooth curve through the factorials that answers such questions. The picture to keep in mind is an integral of a power against a decaying exponential: whenever $\int t^{\text{power}}e^{-t}\,\dd t$ appears, the answer is a value of $\Gamma$. The **beta function** $B$ does the same job for products of powers on the interval from $0$ to $1$, and reduces to three gamma functions.

## The gamma function

For a complex number $z$ with $\mathrm{Re}\,z>0$, Euler's integral defines

$$
\Gamma(z)=\int_0^\infty t^{z-1}e^{-t}\,\dd t .
$$

Both $z$ and $t$ are pure numbers, and so is $\Gamma(z)$. The exponential makes the integral converge at large $t$; the condition on $z$ is needed at $t=0$, where $t^{z-1}$ must be integrable.

**It extends the factorial.** Integrate by parts, differentiating the power:

$$
\Gamma(z+1)=\int_0^\infty t^{z}e^{-t}\,\dd t=\Big[-t^{z}e^{-t}\Big]_0^\infty+z\int_0^\infty t^{z-1}e^{-t}\,\dd t=z\,\Gamma(z).
$$

Since $\Gamma(1)=\int_0^\infty e^{-t}\,\dd t=1$, repeated use gives $\Gamma(n+1)=n(n-1)\cdots1=n!$ for every integer $n\ge0$. Many other curves pass through the factorials. The *Bohr–Mollerup theorem* says why this one is singled out: for $x>0$ it is the only one with $\Gamma(1)=1$ and $\Gamma(x+1)=x\,\Gamma(x)$ whose logarithm is a convex function.

**Half-integers.** Put $t=s^2$, so $\dd t=2s\,\dd s$. Then $\Gamma(\tfrac12)=2\int_0^\infty e^{-s^2}\,\dd s=\sqrt\pi$, a Gaussian integral. The recursion does the rest: $\Gamma(\tfrac32)=\tfrac12\sqrt\pi\approx0.886$ and $\Gamma(\tfrac52)=\tfrac32\cdot\tfrac12\sqrt\pi\approx1.329$. The same substitution, for real $p>-1$, gives the general Gaussian moment

$$
\int_0^\infty s^{p}e^{-s^2}\,\dd s=\tfrac12\,\Gamma\!\left(\frac{p+1}2\right).
$$

## Negative arguments and poles

The integral diverges for $\mathrm{Re}\,z\le0$, but the recursion can be read backwards. Applying it $n+1$ times,

$$
\Gamma(z)=\frac{\Gamma(z+n+1)}{z(z+1)\cdots(z+n)} .
$$

The right side makes sense for $\mathrm{Re}\,z>-n-1$, apart from the zeros of the denominator. This is an [analytic continuation](../../analysis/complex-analysis/analytic-continuation.md) of $\Gamma$ to all complex $z$ except $0,-1,-2,\dots$ At $z=-n$ the last factor vanishes and leaves a simple pole with residue

$$
\frac{\Gamma(1)}{(-n)(-n+1)\cdots(-1)}=\frac{(-1)^n}{n!}.
$$

For $n=0$ the residue is $1$, so $\Gamma(z)\simeq1/z$ near the origin. This is just what $\Gamma(z)=\Gamma(z+1)/z$ says, since $\Gamma(1)=1$. The function never vanishes, so its reciprocal $1/\Gamma$ is finite everywhere and equals zero at the poles of $\Gamma$. That is why series with a gamma function in the denominator often simply lose some of their terms at integer values of a parameter. The left panel of the figure shows the poles, with the sign of $\Gamma$ alternating from one interval to the next.

![Left: the gamma function on the real axis; for positive x it passes through the factorials (dots) with a minimum of 0.886 near x = 1.46, and at 0, −1, −2, −3 it has poles, between which its sign alternates. Right: the volume of the unit ball against the dimension; dots are whole dimensions, the dashed curve is the formula with the gamma function in between.](../../../figures/differential-equations/special-functions/gamma-function-and-ball-volume.svg)

## The beta function

For $\mathrm{Re}\,x>0$ and $\mathrm{Re}\,y>0$,

$$
B(x,y)=\int_0^1t^{x-1}(1-t)^{y-1}\,\dd t=\frac{\Gamma(x)\,\Gamma(y)}{\Gamma(x+y)} .
$$

To prove the second equality, write the product as a double integral over $a,b>0$:

$$
\Gamma(x)\,\Gamma(y)=\int_0^\infty\!\!\int_0^\infty a^{x-1}b^{y-1}e^{-(a+b)}\,\dd a\,\dd b .
$$

Change variables to the sum $u=a+b$ and the fraction $t=a/u$, so $a=ut$ and $b=u(1-t)$. The Jacobian determinant has absolute value $u$. The powers of $u$ collect into $u^{(x-1)+(y-1)+1}=u^{x+y-1}$, and the integral factorizes:

$$
\Gamma(x)\,\Gamma(y)=\int_0^\infty u^{x+y-1}e^{-u}\,\dd u\;\int_0^1t^{x-1}(1-t)^{y-1}\,\dd t=\Gamma(x+y)\,B(x,y).
$$

Two other forms are often met. With $t=\sin^2\theta$,

$$
B(x,y)=2\int_0^{\pi/2}\sin^{2x-1}\theta\,\cos^{2y-1}\theta\,\dd\theta .
$$

With $t=e^{v}/(1+e^v)$ and $y=1-x$, for $0<x<1$, the integral becomes $\int_{-\infty}^\infty e^{xv}/(1+e^v)\,\dd v$. The [residue theorem](../../analysis/complex-analysis/residue-theorem.md), applied to a rectangle of height $2\pi$, evaluates it as $\pi/\sin\pi x$. As $\Gamma(1)=1$, this is the **reflection formula** $\Gamma(x)\,\Gamma(1-x)=\pi/\sin\pi x$, which continues to all non-integer complex $x$. At $x=\tfrac12$ it gives $\Gamma(\tfrac12)^2=\pi$ again.

## Large arguments: Stirling's formula

For large positive $z$ the integrand $t^ze^{-t}$ of $\Gamma(z+1)$ is a narrow peak at $t=z$. Set $t=z+s\sqrt z$ and expand the exponent:

$$
z\ln t-t=z\ln z-z-\frac{s^2}2+O\!\left(\frac{s^3}{\sqrt z}\right).
$$

Keeping the Gaussian term, with $\dd t=\sqrt z\,\dd s$ and $\int_{-\infty}^{\infty} e^{-s^2/2}\,\dd s=\sqrt{2\pi}$,

$$
\Gamma(z+1)\simeq\sqrt{2\pi z}\left(\frac ze\right)^z .
$$

This is the [saddle-point method](../../analysis/complex-analysis/saddle-point-and-stationary-phase-methods.md) in its best-known use. The formula falls short by a relative amount of about $1/(12z)$: at $z=10$ it gives $3.599\times10^6$ against $10!=3\,628\,800$, which is $0.83\%$ low, and $1/120$ is $0.83\%$.

In statistical mechanics one usually writes $\ln N!\approx N\ln N-N$. The neglected term $\tfrac12\ln(2\pi N)$ is only $27$ for $N=10^{23}$, while the terms kept amount to $5.2\times10^{24}$.

## Worked examples

**A beta integral.** Directly, $B(2,3)=\int_0^1t(1-2t+t^2)\,\dd t=\tfrac12-\tfrac23+\tfrac14=\tfrac1{12}$. By the formula, $\Gamma(2)\Gamma(3)/\Gamma(5)=1\cdot2/24=\tfrac1{12}$.

**Speeds in a gas.** The [distribution of molecular speeds](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md) is $f(v)=\frac{4}{\sqrt\pi}\frac{v^2}{v_p^3}e^{-v^2/v_p^2}$, where $v_p=\sqrt{2k_BT/m}$ is the most probable speed, $k_B$ Boltzmann's constant, $T$ the temperature and $m$ the molecular mass. With $s=v/v_p$ and the moment formula above, every average of a power of $v$ comes at once:

$$
\langle v^p\rangle=\frac{4\,v_p^{\,p}}{\sqrt\pi}\int_0^\infty s^{p+2}e^{-s^2}\,\dd s=\frac{2}{\sqrt\pi}\,\Gamma\!\left(\frac{p+3}2\right)v_p^{\,p}.
$$

For nitrogen at $300\unit{K}$, $m=4.652\times10^{-26}\unit{kg}$ and $v_p=422\unit{m/s}$. The mean speed is $\frac{2}{\sqrt\pi}\,\Gamma(2)\,v_p=1.128\,v_p=476\unit{m/s}$. For $p=2$, $\Gamma(\tfrac52)=\tfrac34\sqrt\pi$ gives $\langle v^2\rangle=\tfrac32v_p^2$ and a root-mean-square speed of $517\unit{m/s}$. The case $p=0$ gives $1$, so the distribution is normalized.

**The volume of a ball.** Integrate $e^{-r^2}$ over $n$-dimensional space. As a product of $n$ one-dimensional integrals it is $\pi^{n/2}$. In shells it is $S\int_0^\infty r^{n-1}e^{-r^2}\,\dd r=\tfrac12S\,\Gamma(\tfrac n2)$, where $S$ is the surface area of the unit sphere. Hence $S=2\pi^{n/2}/\Gamma(\tfrac n2)$, and the volume of the unit ball is

$$
V_n=\int_0^1S\,r^{n-1}\,\dd r=\frac Sn=\frac{\pi^{n/2}}{\Gamma(\frac n2+1)} .
$$

This gives $V_1=2$ (the length from $-1$ to $1$), $V_2=\pi$ and $V_3=\pi^{3/2}/(\tfrac34\sqrt\pi)=\tfrac43\pi$, as it should. The right panel of the figure shows a surprise: $V_n$ peaks at $V_5\approx5.26$ and then tends to zero, because the gamma function in the denominator eventually outgrows the exponential $\pi^{n/2}$. The unit ball sits inside a cube of side $2$ and volume $2^n$. In high dimensions it fills almost none of that cube, which is one reason why sampling a high-dimensional box at random is a poor way to find a small region inside it.

## Common mistakes

- **Shifting by one.** $\Gamma(n)$ is $(n-1)!$, not $n!$. In particular $\Gamma(1)=\Gamma(2)=1$.
- **Leaving units inside.** The integration variable must be dimensionless. For $\int_0^\infty t^{z-1}e^{-\alpha t}\,\dd t$, with $t$ a time and $\alpha$ a rate, substitute first: the result is $\alpha^{-z}\,\Gamma(z)$, and $\alpha^{-z}$ carries the units.
- **Using the integral where it diverges.** For $z=-\tfrac12$ Euler's integral is infinite, yet the continued function has the finite value $\Gamma(\tfrac12)/(-\tfrac12)=-2\sqrt\pi$.
- **Dropping the square root in Stirling's formula.** This is harmless in $\ln N!$ but wrong by the large factor $\sqrt{2\pi N}$ in $N!$ itself.

## Connections

The gamma function is the Mellin transform of $e^{-x}$, as shown in [Hankel and Mellin transforms](../../analysis/fourier-analysis-and-transforms/hankel-and-mellin-transforms.md). It normalizes the series for [Bessel functions](bessel-functions.md) of non-integer order, supplies the coefficients of [hypergeometric functions](hypergeometric-functions.md) and the norms of the [Laguerre polynomials](laguerre-polynomials.md). It also sets the normalization of the [chi-squared and Student distributions](../../probability-and-statistics/statistics/chi-squared-and-student-t-distributions.md). In quantum field theory, dimensional regularization uses the ball formula at non-integer $n$, and the poles of $\Gamma$ then mark the divergences.
