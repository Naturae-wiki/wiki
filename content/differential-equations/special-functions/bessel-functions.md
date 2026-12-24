---
id: differential-equations/special-functions/bessel-functions
title: Bessel functions
summary: Solutions of Bessel's equation, arising in cylindrical and spherical wave problems.
prerequisites: [differential-equations/ordinary-differential-equations/frobenius-method, differential-equations/special-functions/gamma-and-beta-functions]
tags: [bessel, cylindrical-waves, special-functions]
aliases: [funzioni di Bessel]
references:
  - title: "Bessel function"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bessel_function"
    license: "CC-BY-SA-4.0"
    note: "Series from the Frobenius method, second kind at integer order as a limit, linear dependence of integer orders n and −n."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Drop a pebble in a pond and the ripples spread as circles. They oscillate like a sine, but not exactly: the crests get lower as the rings widen, and near the centre the spacing is not quite regular. **Bessel functions** are the sines and cosines of circular geometry. They give the shape of waves on a round drum, in a cylindrical pipe or around a wire, and in most problems where the Laplacian is split in cylindrical coordinates they supply the dependence on the distance from the axis. The picture to keep in mind is a cosine that starts at the centre and slowly dies away outwards, as its energy is shared by ever larger circles.

## Where the equation comes from

Take the [Helmholtz equation](../partial-differential-equations/helmholtz-equation.md) $\nabla^2u+k^2u=0$, with $k$ the wave number in $\mathrm{rad/m}$, in cylindrical coordinates $(\rho,\varphi,z)$. [Separate the variables](../partial-differential-equations/separation-of-variables.md) with $u=R(\rho)\,e^{\mathrm im\varphi}\,e^{\mathrm ik_zz}$. The radial factor obeys

$$
R''+\frac1\rho R'+\left(k^2-k_z^2-\frac{m^2}{\rho^2}\right)R=0 .
$$

If $k>k_z$, define the transverse wave number $\kappa=\sqrt{k^2-k_z^2}$ and the dimensionless variable $x=\kappa\rho$. Multiplying by $\rho^2$ gives **Bessel's equation**

$$
x^2y''+x\,y'+(x^2-\nu^2)\,y=0 .
$$

The number $\nu\ge0$ is the **order**. Here $\nu=|m|$, an integer because $u$ must return to itself after a full turn in $\varphi$. Other problems lead to other orders.

## The series solution

The point $x=0$ is a regular singular point, so the [Frobenius method](../ordinary-differential-equations/frobenius-method.md) applies. Insert $y=\sum_{n\ge0}a_nx^{n+s}$. The combination $x^2y''+xy'$ multiplies $x^{n+s}$ by $(n+s)^2$, so

$$
\left[(n+s)^2-\nu^2\right]a_n+a_{n-2}=0 .
$$

For $n=0$ there is no $a_{-2}$, and $a_0\ne0$ requires $s=\pm\nu$. Take $s=\nu$. For $n=1$ the bracket is $2\nu+1\neq0$, so $a_1=0$, and with it all odd coefficients. For $n=2j$ the bracket is $4j(j+\nu)$, hence $a_{2j}=-a_{2j-2}/[4j(j+\nu)]$. Choosing $a_0=1/[2^\nu\,\Gamma(\nu+1)]$, with $\Gamma$ the [gamma function](gamma-and-beta-functions.md), gives the **Bessel function of the first kind**

$$
J_\nu(x)=\sum_{j=0}^\infty\frac{(-1)^j}{j!\,\Gamma(j+\nu+1)}\left(\frac x2\right)^{2j+\nu}.
$$

The factorials make the series converge for every $x$. Near the origin $J_\nu\simeq(x/2)^\nu/\Gamma(\nu+1)$: only $J_0$ is non-zero at the centre, where it equals $1$.

**A second solution.** For non-integer $\nu$, the root $s=-\nu$ gives an independent solution $J_{-\nu}$. For an integer $n$ it does not, because $J_{-n}=(-1)^nJ_n$. The combination

$$
Y_\nu=\frac{J_\nu\cos\nu\pi-J_{-\nu}}{\sin\nu\pi},
$$

with a limit taken at integer order, is always independent of $J_\nu$. It is the **Bessel function of the second kind**, and it diverges at $x=0$. A solid disc or a full pipe therefore uses only $J_\nu$; a ring or a coaxial cable, which excludes the axis, needs both.

## Behaviour far from the axis

Write $y=u/\sqrt x$. Substituting in Bessel's equation removes the first derivative:

$$
u''+\left(1-\frac{\nu^2-\frac14}{x^2}\right)u=0 .
$$

For $x\gg\nu$ this is $u''+u=0$, so $u$ becomes a sinusoid and $y$ a sinusoid divided by $\sqrt x$. The exact amplitude and phase need more work, for instance the [stationary-phase method](../../analysis/complex-analysis/saddle-point-and-stationary-phase-methods.md) applied to an integral formula for $J_\nu$. They are

$$
J_\nu(x)\simeq\sqrt{\frac2{\pi x}}\,\cos\!\left(x-\frac{\nu\pi}2-\frac\pi4\right).
$$

At $x=10$ and $\nu=0$ this gives $-0.2468$; the true value is $-0.2459$. The factor $x^{-1/2}$ is energy conservation: intensity goes as amplitude squared, and the circumference that shares it grows as $x$.

For $\nu=\tfrac12$ the term $\nu^2-\tfrac14$ vanishes and the solution is exact, $J_{1/2}(x)=\sqrt{2/(\pi x)}\,\sin x$. Orders $\ell+\tfrac12$ arise in spherical coordinates, through the **spherical Bessel functions** $j_\ell(x)=\sqrt{\pi/(2x)}\,J_{\ell+1/2}(x)$; the first is $j_0=\sin x/x$.

## Zeros, orthogonality and recurrences

Each $J_\nu$ has infinitely many positive zeros $j_{\nu,1}<j_{\nu,2}<\dots$, whose spacing tends to $\pi$. For $J_0$ they are $2.405$, $5.520$, $8.654$, …; for $J_1$, $3.832$, $7.016$, $10.173$, …. They play the part that multiples of $\pi$ play for the sine. If $u$ must vanish at $\rho=a$, the allowed radial functions are $J_\nu(j_{\nu,s}\,\rho/a)$ for $s=1,2,\dots$ Multiplying the radial equation by $\rho$ puts it in [Sturm–Liouville](../ordinary-differential-equations/sturm-liouville-problems.md) form with weight $\rho$, which gives orthogonality. With the norm, quoted here,

$$
\int_0^aJ_\nu\!\left(\frac{j_{\nu,s}\,\rho}a\right)J_\nu\!\left(\frac{j_{\nu,s'}\,\rho}a\right)\rho\,\dd\rho=\frac{a^2}2\left[J_{\nu+1}(j_{\nu,s})\right]^2\delta_{ss'} .
$$

This is what allows any starting shape of a drum to be expanded in modes.

Neighbouring orders are related. Multiplying the series by $x^{\nu}$ or $x^{-\nu}$ and differentiating term by term gives

$$
\frac{\dd}{\dd x}\left[x^\nu J_\nu\right]=x^\nu J_{\nu-1},\qquad \frac{\dd}{\dd x}\left[x^{-\nu}J_\nu\right]=-x^{-\nu}J_{\nu+1}.
$$

In particular $J_0'=-J_1$. Expanding both derivatives and subtracting or adding, $J_{\nu-1}+J_{\nu+1}=\frac{2\nu}xJ_\nu$ and $J_{\nu-1}-J_{\nu+1}=2J_\nu'$.

## Worked examples

**A value from the series.** For $\nu=0$ and $x=1$ the terms are $(-1)^j/(4^j\,j!^2)$:

$$
J_0(1)=1-0.25+0.015625-0.000434+0.000007-\dots=0.7652 .
$$

**A circular drum.** A membrane of radius $a=0.20\unit{m}$, clamped at the rim, carries waves of speed $c=100\unit{m/s}$, set by its tension and its mass per unit area. There is no $z$, so $\kappa=k=\omega/c$, with $\omega$ the angular frequency. The modes are

$$
u=J_m\!\left(j_{m,s}\frac\rho a\right)\cos(m\varphi)\cos(\omega_{ms}t),\qquad \omega_{ms}=\frac{j_{m,s}\,c}a .
$$

The units are right: $c/a$ is an inverse time. The lowest mode, $(m,s)=(0,1)$, has $\omega=2.405\times100/0.20=1202\unit{rad/s}$, or $191\unit{Hz}$. The next frequencies are $305$, $409$, $439$ and $508\unit{Hz}$, for $(1,1)$, $(2,1)$, $(0,2)$ and $(3,1)$. Their ratios to the first, $1.593$, $2.136$, $2.295$ and $2.653$, are not whole numbers. A [string](../../mechanics/mechanical-waves/normal-modes-of-a-string.md) has overtones at $2,3,4,\dots$ times the fundamental, which the ear merges into one pitch; a drum has a much vaguer one. The figure shows why the order of the modes is not obvious: the ring-shaped mode $(0,2)$, with one nodal circle inside the rim, comes after $(2,1)$, which has two nodal diameters. A stroke at the centre excites only the modes with $m=0$, since all the others have a node there; a stroke near the edge brings in the rest and sounds different.

![Left: the Bessel functions of order 0, 1 and 2; only order 0 is non-zero at the origin, and the oscillations die away slowly. Marks on the axis show their zeros. Right: the six lowest modes of a circular drum, labelled by the number m of nodal diameters and by s, the number of nodal circles counting the rim, with their frequencies relative to the first. Shaded parts move up while white parts move down.](../../../figures/differential-equations/special-functions/bessel-functions-and-drum-modes.svg)

## Common mistakes

- **Keeping $Y_\nu$ on the axis.** If the region contains $\rho=0$ and has no source there, its coefficient must be zero.
- **Treating the zeros as multiples of $\pi$.** They are close to evenly spaced, but not integer multiples of the first: $j_{0,2}/j_{0,1}=2.295$.
- **Forgetting the weight $\rho$** in the orthogonality integral. It is the $\rho$ of the area element $\rho\,\dd\rho\,\dd\varphi$.
- **Using $J_\nu$ when nothing oscillates.** If $k_z>k$, or for Laplace's equation with $e^{\pm k_zz}$ replaced by $\cos k_zz$, the sign of the $x^2$ term changes. The solutions are the **modified Bessel functions** $I_\nu$, growing, and $K_\nu$, decaying, just as $\sinh$ and $e^{-x}$ replace the sine.
- **Applying the large-$x$ formula too early.** It needs $x$ large compared with $\nu^2$, not only with $1$.

## Connections

Bessel functions are the kernel of the [Hankel transform](../../analysis/fourier-analysis-and-transforms/hankel-and-mellin-transforms.md), where $J_1$ also gives the diffraction pattern of a round hole. [Airy functions](airy-functions.md) can be written with orders $\pm\tfrac13$. In physics they describe the modes of cylindrical waveguides and optical fibres, [conduction of heat](../partial-differential-equations/heat-equation.md) in a cylinder, and free quantum particles with definite angular momentum: $J_m$ in two dimensions, $j_\ell$ in three.
