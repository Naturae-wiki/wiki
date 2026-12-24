---
id: differential-equations/special-functions/spherical-harmonics
title: Spherical harmonics
summary: Angular eigenfunctions of the Laplacian on the sphere, labeled by degree and order.
prerequisites: [differential-equations/special-functions/legendre-polynomials, differential-equations/partial-differential-equations/separation-of-variables]
tags: [spherical-harmonics, angular-momentum, sphere]
aliases: [armoniche sferiche]
references:
  - title: "Spherical harmonics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Spherical_harmonics"
    license: "CC-BY-SA-4.0"
    note: "Condon–Shortley phase and where it is used, parity, and the count of nodal circles in longitude and latitude."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A note on a string can be split into sines, a fundamental and its overtones. The **spherical harmonics** $Y_\ell^m$ do the same for a function on a sphere: the temperature over the Earth, the shape of an atomic orbital, the field around a magnet. The degree $\ell$ says how fine the pattern is, and the order $m$ how it is shared between north–south and east–west. The picture to keep in mind is a ball cut into patches by circles, with the function changing sign from patch to patch: a harmonic of degree $\ell$ has $\ell$ such circles. What makes these patterns special is that the Laplacian on the sphere only multiplies each by a number, just as a second derivative does to a sine.

## Definition

Let $\theta\in[0,\pi]$ be the polar angle, measured from the $z$-axis, and $\varphi\in[0,2\pi)$ the azimuth. The angular part of the [Laplacian](../../geometry/vector-and-tensor-calculus/laplacian.md) is the operator

$$
\Lambda=\frac{1}{\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\,\frac{\partial}{\partial\theta}\right)+\frac{1}{\sin^2\theta}\frac{\partial^2}{\partial\varphi^2},\qquad \nabla^2=\frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial}{\partial r}\right)+\frac{\Lambda}{r^2} .
$$

The spherical harmonics are its eigenfunctions, $\Lambda Y_\ell^m=-\ell(\ell+1)\,Y_\ell^m$, for $\ell=0,1,2,\dots$ and $m=-\ell,\dots,\ell$:

$$
Y_\ell^m(\theta,\varphi)=\sqrt{\frac{2\ell+1}{4\pi}\,\frac{(\ell-m)!}{(\ell+m)!}}\;P_\ell^m(\cos\theta)\,e^{\mathrm i m\varphi}.
$$

For $m\ge0$ the **associated Legendre functions** come from the [Legendre polynomials](legendre-polynomials.md) $P_\ell$ by

$$
P_\ell^m(x)=(-1)^m\,(1-x^2)^{m/2}\,\frac{\dd^m}{\dd x^m}P_\ell(x),
$$

and negative orders follow from $Y_\ell^{-m}=(-1)^m\,(Y_\ell^m)^*$, where the star is complex conjugation. The sign $(-1)^m$ in $P_\ell^m$ is the *Condon–Shortley phase*, usual in quantum mechanics. Everything here is dimensionless. The first few are

$$
Y_0^0=\frac{1}{\sqrt{4\pi}},\qquad Y_1^0=\sqrt{\frac{3}{4\pi}}\cos\theta,\qquad Y_1^{\pm1}=\mp\sqrt{\frac{3}{8\pi}}\sin\theta\,e^{\pm\mathrm i\varphi},
$$

$$
Y_2^0=\sqrt{\frac{5}{16\pi}}\,(3\cos^2\theta-1),\qquad Y_2^{\pm2}=\sqrt{\frac{15}{32\pi}}\sin^2\theta\,e^{\pm2\mathrm i\varphi}.
$$

## Why the labels are integers

[Separate the variables](../partial-differential-equations/separation-of-variables.md) in $\Lambda Y=-\lambda Y$ with $Y=\Theta(\theta)\,\Phi(\varphi)$. Multiplying by $\sin^2\theta/Y$ splits it into

$$
\frac{\Phi''}{\Phi}=-m^2,\qquad \sin\theta\,\frac{\dd}{\dd\theta}\!\left(\sin\theta\,\frac{\dd\Theta}{\dd\theta}\right)+\left(\lambda\sin^2\theta-m^2\right)\Theta=0 .
$$

The first gives $\Phi=e^{\mathrm im\varphi}$. Going once round the axis returns to the same point, so $e^{2\pi\mathrm im}=1$ and $m$ is an **integer**. The second equation, with $x=\cos\theta$, is the associated Legendre equation. For $m=0$ it is Legendre's own, whose solutions blow up at a pole unless $\lambda=\ell(\ell+1)$ with integer $\ell\ge0$. For other $m$ the same condition holds, with the bounded solution $P_\ell^m$. Differentiating a polynomial of degree $\ell$ more than $\ell$ times gives zero, hence $|m|\le\ell$.

**A second view, and a check of the count.** By the formula for $\nabla^2$, the function $r^\ell Y_\ell^m$ satisfies Laplace's equation, since $\frac{\dd}{\dd r}(r^2\,\ell\,r^{\ell-1})=\ell(\ell+1)\,r^\ell$. These functions are the homogeneous polynomials of degree $\ell$ in $x,y,z$ with zero Laplacian; for example $rY_1^0\propto z$ and $rY_1^{\pm1}\propto x\pm\mathrm iy$. Such polynomials have $\tfrac12(\ell+1)(\ell+2)$ coefficients. Their Laplacian is a polynomial of degree $\ell-2$, and requiring it to vanish imposes $\tfrac12\ell(\ell-1)$ independent conditions. What is left is $2\ell+1$, the number of values of $m$.

![Four harmonics of degree 3, seen from slightly above the equator, with the axis marked at the top. Lines show where the real part vanishes; shaded regions have one sign and white regions the other. As m grows from 0 to 3, circles of latitude are traded for meridian circles, and the total is always 3.](../../../figures/differential-equations/special-functions/spherical-harmonic-nodal-lines.svg)

The figure shows the real part of $Y_3^m$. Of its $\ell$ nodal circles, $m$ are meridian circles, from $\cos m\varphi=0$, and $\ell-m$ are circles of latitude, from the zeros of $P_\ell^m$. Around the equator the wavelength of the pattern is at least $2\pi/\ell$ radians, so high degree means fine detail.

## Orthonormality and expansion

With the element of solid angle $\dd\Omega=\sin\theta\,\dd\theta\,\dd\varphi$,

$$
\int (Y_\ell^m)^*\,Y_{\ell'}^{m'}\,\dd\Omega=\delta_{\ell\ell'}\,\delta_{mm'} .
$$

Different $m$ are orthogonal through the integral over $\varphi$. For equal $m$ and different $\ell$, the $\theta$ equation is a [Sturm–Liouville problem](../ordinary-differential-equations/sturm-liouville-problems.md), which gives orthogonality. The square root in the definition sets the norm to one. The set is complete, so any square-integrable function on the sphere is

$$
f(\theta,\varphi)=\sum_{\ell=0}^\infty\sum_{m=-\ell}^{\ell}f_{\ell m}\,Y_\ell^m,\qquad f_{\ell m}=\int (Y_\ell^m)^*f\,\dd\Omega .
$$

Up to degree $L$ there are $\sum_{\ell=0}^{L}(2\ell+1)=(L+1)^2$ coefficients. Under inversion through the centre, $\theta\to\pi-\theta$ and $\varphi\to\varphi+\pi$, every $Y_\ell^m$ is multiplied by $(-1)^\ell$, because $r^\ell Y_\ell^m$ is a homogeneous polynomial of degree $\ell$.

## The addition theorem

A rotation leaves $\Lambda$ unchanged, so it turns a harmonic of degree $\ell$ into a combination of the $2\ell+1$ harmonics of the same degree, with coefficients that form a unitary matrix. The sum $K=\sum_mY_\ell^m(\Omega)\,Y_\ell^m(\Omega')^*$ is therefore the same after rotating both directions together, and can depend only on the angle $\gamma$ between them. Evaluate it with $\Omega'$ on the $z$-axis. There $\sin\theta'=0$ kills every term except $m=0$, for which $Y_\ell^0(\Omega')=\sqrt{(2\ell+1)/4\pi}$, and $\Omega$ has polar angle $\gamma$. The result is

$$
\sum_{m=-\ell}^{\ell}Y_\ell^m(\Omega)\,Y_\ell^m(\Omega')^*=\frac{2\ell+1}{4\pi}\,P_\ell(\cos\gamma).
$$

The theorem turns the multipole expansion of $1/|\vec r-\vec r'|$ in Legendre polynomials, which involves the angle between two points, into a sum of products in which each factor depends on one point only.

**Check.** For $\ell=1$ and equal directions the left side is $\frac{3}{4\pi}\cos^2\theta+2\cdot\frac{3}{8\pi}\sin^2\theta=\frac3{4\pi}$, independent of direction, as $P_1(1)=1$ requires. In an atom this is why a filled subshell is spherically symmetric.

## Worked examples

**Expanding a function.** Take $f=\sin^2\theta\cos^2\varphi$, the square of the $x$-component of the unit vector. Since $\cos^2\varphi=\tfrac12+\tfrac14(e^{2\mathrm i\varphi}+e^{-2\mathrm i\varphi})$, only $\ell=0$ and $\ell=2$ are needed:

$$
f=\frac{\sqrt{4\pi}}{3}\,Y_0^0-\frac13\sqrt{\frac{4\pi}5}\,Y_2^0+\sqrt{\frac{2\pi}{15}}\left(Y_2^2+Y_2^{-2}\right).
$$

The coefficients are $1.182$, $-0.528$ and $0.647$ (twice). The sum of their squares is $4\pi\left(\tfrac19+\tfrac1{45}+\tfrac1{15}\right)=\tfrac{4\pi}5=2.513$, equal to $\int f^2\,\dd\Omega$, as orthonormality demands.

**A rotating molecule.** In quantum mechanics the squared orbital angular momentum operator is $\hat L^2=-\hbar^2\Lambda$ and its $z$-component is $\hat L_z=-\mathrm i\hbar\,\partial/\partial\varphi$, with $\hbar$ the reduced Planck constant. So $Y_\ell^m$ has the definite values $\hbar^2\ell(\ell+1)$ and $\hbar m$. A rigid molecule with moment of inertia $I$ has energies $E_\ell=\hbar^2\ell(\ell+1)/(2I)$. For carbon monoxide the reduced mass is $1.139\times10^{-26}\unit{kg}$ and the bond length $1.128\times10^{-10}\unit{m}$, so $I=1.449\times10^{-46}\unit{kg\,m^2}$. The step from $\ell=0$ to $\ell=1$ is $\hbar^2/I=7.68\times10^{-23}\unit{J}$, a photon frequency of $116\unit{GHz}$. The observed line, widely used in radio astronomy, is at $115\unit{GHz}$; the vibrating bond is on average slightly longer than the value used.

## Common mistakes

- **Swapping the angles.** Many mathematics texts and some software call the azimuth $\theta$ and the polar angle $\varphi$. Check before using a library.
- **Counting the phase twice.** The factor $(-1)^m$ belongs in $P_\ell^m$ or in $Y_\ell^m$, not in both. Geophysics often omits it and uses a different normalization too.
- **Reading $m$ as a direction.** It is tied to the chosen $z$-axis. Rotating the axes mixes different $m$, but never different $\ell$.
- **Forgetting the $m\neq0$ harmonics are complex.** For $m\ne0$ the modulus of $Y_\ell^m$ does not depend on $\varphi$. The familiar lobed orbitals $p_x$ and $p_y$ are real combinations of $m=\pm1$.

## Connections

In electrostatics, outside a charge density $\rho$ of finite size, the potential in SI units is $\frac{1}{4\pi\varepsilon_0}\sum_{\ell m}\frac{4\pi}{2\ell+1}\frac{q_{\ell m}}{r^{\ell+1}}Y_\ell^m$, with multipole moments $q_{\ell m}=\int (Y_\ell^m)^*\,r^\ell\rho\,\dd V$ and $\varepsilon_0$ the vacuum permittivity. In quantum mechanics the harmonics are the angular part of every state in a central potential, multiplied in the hydrogen atom by radial functions built from [Laguerre polynomials](laguerre-polynomials.md). They carry the integer representations of the [rotation group](../../algebra/lie-groups-and-lie-algebras/so3-group.md) and are the model for [tensor operators](../../quantum-mechanics/angular-momentum/tensor-operators.md). In cosmology the temperature map of the microwave background is analysed in $Y_\ell^m$, where degree $\ell$ corresponds to an angle of roughly $180^\circ/\ell$.
