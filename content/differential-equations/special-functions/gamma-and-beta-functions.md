---
id: differential-equations/special-functions/gamma-and-beta-functions
title: Gamma and Beta functions
summary: Extensions of the factorial to non-integers and the related Euler integral of the first kind.
prerequisites: []
tags: [gamma-function, beta-function, factorial]
aliases: [funzioni Gamma e Beta, funzione Gamma, funzione Beta]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The gamma function extends the factorial from the integers to the complex plane, and the beta function packages a family of integrals over $[0,1]$ in terms of it. They turn up whenever a physical result involves $n!$ for non-integer $n$: volumes of spheres in $n$ dimensions, partition functions, normalization constants of special functions, scattering amplitudes.

## The gamma function

For $\mathrm{Re}\,z>0$ the Euler integral defines

$$
\Gamma(z)=\int_0^\infty t^{z-1}e^{-t}\,\dd t .
$$

Integration by parts gives the functional equation $\Gamma(z+1)=z\,\Gamma(z)$. Since $\Gamma(1)=\int_0^\infty e^{-t}\dd t=1$, it follows that $\Gamma(n+1)=n!$ for integer $n\ge0$. The relation $\Gamma(z)=\Gamma(z+1)/z$ continues $\Gamma$ to all complex $z$ except $z=0,-1,-2,\dots$, where it has simple poles. Further identities: the reflection formula $\Gamma(z)\Gamma(1-z)=\pi/\sin(\pi z)$, which gives $\Gamma(\tfrac12)=\sqrt\pi$, and the Gaussian integral connection $\int_0^\infty x^{2m}e^{-x^2}\dd x=\tfrac12\Gamma(m+\tfrac12)$. Half-integer values follow by recursion: $\Gamma(\tfrac32)=\tfrac12\sqrt\pi$, $\Gamma(\tfrac52)=\tfrac34\sqrt\pi\approx1.3293$.

## The beta function

For $\mathrm{Re}\,x,\mathrm{Re}\,y>0$,

$$
B(x,y)=\int_0^1t^{x-1}(1-t)^{y-1}\,\dd t=\frac{\Gamma(x)\,\Gamma(y)}{\Gamma(x+y)} .
$$

It is symmetric, $B(x,y)=B(y,x)$. The relation to $\Gamma$ follows by writing $\Gamma(x)\Gamma(y)$ as a double integral and changing variables to $u=a+b$, $t=a/u$. The substitution $t=\sin^2\theta$ gives the trigonometric form $2\int_0^{\pi/2}\sin^{2x-1}\theta\cos^{2y-1}\theta\,\dd\theta=B(x,y)$.

## Asymptotics: Stirling's formula

For large positive $z$,

$$
\Gamma(z+1)\simeq\sqrt{2\pi z}\left(\frac ze\right)^z ,
$$

with relative error about $1/(12z)$. This justifies replacing $\ln N!$ by $N\ln N-N$ in statistical mechanics. Check: for $z=10$ the formula gives $3.599\times10^6$ against $10!=3\,628\,800$, an error of $0.83\%$, close to $1/120=0.83\%$.

## Worked examples

**Beta integral.** $B(2,3)=\int_0^1t(1-t)^2\dd t=\tfrac12-\tfrac23+\tfrac14=\tfrac1{12}$. From the formula: $\Gamma(2)\Gamma(3)/\Gamma(5)=1!\cdot2!/4!=2/24=\tfrac1{12}$. Both agree.

**Volume of a ball.** The volume of the unit ball in $n$ dimensions is $V_n=\pi^{n/2}/\Gamma(\tfrac n2+1)$. For $n=3$: $\Gamma(\tfrac52)=\tfrac34\sqrt\pi$, so $V_3=\pi^{3/2}\cdot\frac{4}{3\sqrt\pi}=\frac{4\pi}3\approx4.189$. For $n=2$: $\pi/\Gamma(2)=\pi$. For $n=1$: $\sqrt\pi/\Gamma(\tfrac32)=\sqrt\pi/(\tfrac12\sqrt\pi)=2$, the length of $[-1,1]$. The formula derives from $\int e^{-r^2}\dd^nx=\pi^{n/2}$ evaluated in polar form, which is a Mellin-type integral giving $\tfrac12 S_{n-1}\Gamma(n/2)$, where $S_{n-1}$ is the area of the unit sphere (compare the Mellin transform of $e^{-x}$ in [Hankel and Mellin transforms](../../analysis/fourier-analysis-and-transforms/hankel-and-mellin-transforms.md)).

## Use in physics

Gamma functions appear in the normalization of Bessel functions and hypergeometric series, in the density of states in $n$ dimensions, in dimensional regularization of loop integrals in field theory and in the calculation of moments of Maxwell–Boltzmann distributions. Dimensional check: since the integrand $t^{z-1}e^{-t}\dd t$ is built from a dimensionless variable, $\Gamma$ is dimensionless.
