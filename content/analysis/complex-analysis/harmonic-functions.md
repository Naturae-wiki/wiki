---
id: analysis/complex-analysis/harmonic-functions
title: "Harmonic functions"
summary: "Solutions of Laplace's equation in the plane, the mean value property and the Poisson kernel of the disc."
prerequisites: [analysis/complex-analysis/cauchy-integral-theorem-and-formula]
tags: [complex-analysis, laplace-equation, dirichlet-problem]
aliases: ["funzioni armoniche", "nucleo di Poisson", "proprietà della media"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Guide to Cultivating Complex Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ca"
    license: "CC-BY-SA-4.0"
    note: "ca.tex, chapter Harmonic Functions: real parts of holomorphic functions, maximum principle, Dirichlet problem, Poisson kernel, mean-value property"
---

Heat the rim of a thin metal disc, keeping each point of the rim at a fixed temperature, and wait until nothing changes any more. In the final state no interior point is hotter or colder than the average of its surroundings, for otherwise heat would still flow. Functions with this balance are called harmonic. In the plane they are, locally, the real parts of holomorphic functions, so the tools of complex analysis apply to them: they equal their averages over circles, they have no interior peaks, and in a disc they can be recovered from their boundary values by an explicit integral.

## Definition and link with holomorphic functions

Let $U\subseteq\mathbb{R}^2=\mathbb{C}$ be open. A function $u:U\to\mathbb{R}$ with continuous second partial derivatives is **harmonic** if it satisfies the [Laplace equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md)

$$
\Delta u=u_{xx}+u_{yy}=0\quad\text{on }U .
$$

The real and imaginary parts of a holomorphic function are harmonic, by the [Cauchy-Riemann equations](cauchy-riemann-equations.md). The converse holds on regions without holes.

**Theorem.** If $U$ is simply connected and $u$ is harmonic on $U$, there is a holomorphic $F$ on $U$ with $u=\operatorname{Re}F$.

*Proof.* Let $g=u_x-iu_y$. Its real part $a=u_x$ and imaginary part $b=-u_y$ have continuous first derivatives, and

$$
a_x=u_{xx}=-u_{yy}=b_y,\qquad a_y=u_{xy}=-b_x .
$$

These are the Cauchy-Riemann equations, so $g$ is holomorphic. Since $U$ is simply connected, [Cauchy's theorem](cauchy-integral-theorem-and-formula.md) makes the integrals of $g$ path-independent, and $g$ has a holomorphic primitive $F$. Writing $F=\tilde u+i\tilde v$, we have $F'=\tilde u_x-i\tilde u_y=u_x-iu_y$. So $\tilde u-u$ has zero gradient and is a constant, which can be subtracted from $F$. $\square$

The hypothesis on $U$ cannot be dropped. On the plane without the origin, $u=\ln|z|$ is harmonic. If it were $\operatorname{Re}F$ for a holomorphic $F$, then $F'=u_x-iu_y=(x-iy)/|z|^2=1/z$, and the integral of $F'$ around the unit circle would be $2\pi i$ instead of $0$. On a small disc, which is simply connected, the theorem does apply. As holomorphic functions have derivatives of every order, so do harmonic functions.

## Mean value property and maximum principle

**Theorem (mean value).** If $u$ is harmonic on an open set containing the closed disc $|z-p|\le r$, then

$$
u(p)=\frac{1}{2\pi}\int_0^{2\pi}u(p+re^{i\theta})\,\dd\theta .
$$

*Proof.* The closed disc lies in a slightly larger open disc on which $u$ is still harmonic, and there $u=\operatorname{Re}F$. In Cauchy's integral formula for $F(p)$ put $z=p+re^{i\theta}$, $\dd z=ire^{i\theta}\,\dd\theta$: the result is $F(p)=\frac1{2\pi}\int_0^{2\pi}F(p+re^{i\theta})\,\dd\theta$. Take real parts. $\square$

**Theorem (maximum principle).** Let $D$ be a bounded domain (open and connected), and let $u$ be continuous on the closure $\overline D$ and harmonic in $D$. Then the maximum and the minimum of $u$ over $\overline D$ are attained on the boundary $\partial D$.

*Proof.* The maximum $M$ exists because $\overline D$ is compact. Let $K$ be the set of points of $\overline D$ where $u=M$; it is closed and bounded. Choose a point $p\in K$ whose distance from $\partial D$ is as small as possible. If this distance were $d>0$, then $p\in D$, and for $0<r<d$ the mean of the nonnegative continuous function $M-u$ on the circle $|z-p|=r$ would be $M-u(p)=0$. So $u=M$ on the whole circle. But the circle contains points closer to $\partial D$ than $p$, namely the one in the direction of a nearest boundary point, against the choice of $p$. So $d=0$ and $p\in\partial D$. For the minimum, use $-u$. $\square$

**Consequence.** On a bounded domain, two functions continuous on $\overline D$, harmonic in $D$ and equal on $\partial D$ coincide: their difference has maximum and minimum $0$.

## The Poisson kernel

The *Dirichlet problem* asks for a harmonic function with given boundary values. For the unit disc the solution can be written down. For $0\le r<1$ define the **Poisson kernel**

$$
P_r(\psi)=\frac{1-r^2}{1-2r\cos\psi+r^2} .
$$

**Theorem.** Let $g$ be a continuous real function on the unit circle, written $g(\varphi)$ with period $2\pi$. The function

$$
u(re^{i\theta})=\frac{1}{2\pi}\int_0^{2\pi}P_r(\theta-\varphi)\,g(\varphi)\,\dd\varphi
$$

is harmonic for $r<1$, and $u(z)\to g(\theta_0)$ as $z\to e^{i\theta_0}$. It is the unique solution of the Dirichlet problem.

*Proof.* **Harmonic.** With $z=re^{i\theta}$, multiply numerator and denominator by the conjugate of $e^{i\varphi}-z$:

$$
\operatorname{Re}\frac{e^{i\varphi}+z}{e^{i\varphi}-z}=\frac{1-|z|^2}{|e^{i\varphi}-z|^2}=P_r(\theta-\varphi) .
$$

Since $g$ is real, $u$ is the real part of $\frac1{2\pi}\int_0^{2\pi}\frac{e^{i\varphi}+z}{e^{i\varphi}-z}\,g(\varphi)\,\dd\varphi$. The integrand is holomorphic in $z$ and continuous in both variables for $|z|<1$, so one may differentiate under the integral sign, and the integral is holomorphic.

**Boundary values.** Three facts are used. First, $P_r>0$. Second, its mean is $1$: expanding $\frac{1+s}{1-s}=1+2\sum_{n\ge1}s^n$ with $s=re^{i\psi}$ and taking real parts,

$$
P_r(\psi)=1+2\sum_{n=1}^\infty r^n\cos n\psi,
$$

a uniformly convergent series in which every term but the first integrates to $0$. Third, if $\delta\le|\psi|\le\pi$ and $r\ge\frac12$, the denominator is $(1-r)^2+2r(1-\cos\psi)\ge1-\cos\delta$, so $P_r(\psi)\le(1-r^2)/(1-\cos\delta)$, which tends to $0$ as $r\to1$.

Given $\varepsilon>0$, choose $\delta>0$ such that $|g(\varphi)-g(\theta_0)|<\varepsilon$ when $|\varphi-\theta_0|<2\delta$, and let $G$ be the maximum of $|g|$. If $|\theta-\theta_0|<\delta$, then, because the mean of $P_r$ is $1$,

$$
|u(re^{i\theta})-g(\theta_0)|\le\frac{1}{2\pi}\int_{-\pi}^{\pi}P_r(\psi)\,|g(\theta-\psi)-g(\theta_0)|\,\dd\psi\le\varepsilon+2G\,\frac{1-r^2}{1-\cos\delta} .
$$

The first term bounds the part $|\psi|<\delta$, the second the rest. The last term is below $\varepsilon$ for $r$ near $1$. Uniqueness was shown above. $\square$

For $r=0$ the kernel is $1$, and the formula reduces to the mean value property.

## Worked examples

**Smooth data.** Let $g(\varphi)=\cos^2\varphi=\frac12+\frac12\cos2\varphi$. The function $\operatorname{Re}z^2=r^2\cos2\theta$ is harmonic, so

$$
u=\tfrac12+\tfrac12r^2\cos2\theta=\tfrac12(1+x^2-y^2) .
$$

At $(0.5,0)$ this is $0.625$; evaluating the Poisson integral numerically gives the same. At the centre $u=\frac12$, the mean of $\cos^2$. In general a [Fourier](../fourier-analysis-and-transforms/fourier-series.md) term $\cos n\varphi$ on the rim is damped by $r^n$ inside.

**A jump.** Keep the upper half of the rim at $1$ and the lower half at $0$. The integral still defines a harmonic function, with the right limit at every rim point except the two jumps $\pm1$. The result is

$$
u(x,y)=\frac12+\frac1\pi\arctan\frac{2y}{1-x^2-y^2} .
$$

On the rim the fraction tends to $+\infty$ for $y>0$ and to $-\infty$ for $y<0$, giving $1$ and $0$. At $(0,\frac12)$ it is $\frac12+\frac1\pi\arctan\frac43\approx0.795$, in agreement with the numerical integral. The level lines, drawn on the right in the figure, are arcs of circles through the two jumps, except the level $\frac12$, which is the diameter between them.

![Left: the Poisson kernel for three radii, more and more concentrated at $\psi=0$. Right: level lines of the solution with value $1$ on the upper rim and $0$ on the lower rim](../../../figures/analysis/complex-analysis/poisson-kernel-and-levels.svg)

## Common mistakes

- **Multiplying harmonic functions.** Sums of harmonic functions are harmonic, products in general are not: $x$ is harmonic, but $\Delta(x^2)=2$.
- **Forgetting that the domain must be bounded.** On the half-plane $y>0$ both $0$ and $y$ are harmonic and vanish on the boundary, so uniqueness fails.
- **Assuming a global conjugate.** On a region with a hole, a harmonic function need not be the real part of a holomorphic one, as $\ln|z|$ shows.
- **Mixing normalisations.** Some books include the factor $\frac1{2\pi}$ in the kernel.

## Where it leads

Harmonic functions stay harmonic when composed with holomorphic maps, so the solution for the disc can be carried to other regions by [conformal mappings](conformal-mappings.md). The complex counterpart of the maximum principle is on the page on [Liouville's and maximum modulus theorems](liouville-and-maximum-modulus-theorems.md).
