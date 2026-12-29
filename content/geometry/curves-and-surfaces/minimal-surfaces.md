---
id: geometry/curves-and-surfaces/minimal-surfaces
title: "Minimal surfaces"
summary: "Surfaces of zero mean curvature, such as soap films, the catenoid and the helicoid."
prerequisites: [geometry/curves-and-surfaces/gaussian-curvature, analysis/variational-and-asymptotic-methods/euler-lagrange-equation, calculus/functions-and-numbers/hyperbolic-functions]
tags: [differential-geometry, mean-curvature, calculus-of-variations]
aliases: [superfici minime, catenoide, elicoide]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Minimal surface"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Minimal_surface"
    license: "CC-BY-SA-4.0"
    note: "Equivalent definitions (zero mean curvature, critical point of area), catenoid and helicoid as examples, soap films and pressure, local character. Formulas are derived on this page."
---

Dip a bent wire in soapy water and a film stretches across it. Surface tension pulls the film towards the smallest area it can reach nearby, and at rest no small push makes the area shrink to first order. At each point of such a film the bending in one direction is balanced by an equal and opposite bending in the perpendicular direction, as on a saddle. Surfaces balanced in this way at every point are called minimal, even when, as we shall see, their area is not the least possible.

## Mean curvature

Let $S$ be a regular smooth surface with unit normal $\vec n$, and let $\kappa_1,\kappa_2$ be the principal curvatures at a point, the largest and smallest normal curvatures. Their product is the [Gaussian curvature](gaussian-curvature.md) $K$. Their average

$$
H=\frac{\kappa_1+\kappa_2}2
$$

is the **mean curvature**. In a patch $\vec x(u,v)$ with first fundamental form $E,F,G$ and second fundamental form $L=\vec x_{uu}\cdot\vec n$, $M=\vec x_{uv}\cdot\vec n$, $N=\vec x_{vv}\cdot\vec n$, the principal curvatures are the roots $k$ of $\det\begin{pmatrix}L-kE&M-kF\\M-kF&N-kG\end{pmatrix}=0$. The sum of the roots of this quadratic gives

$$
H=\frac{EN-2FM+GL}{2(EG-F^2)} .
$$

**Definition.** $S$ is a **minimal surface** if $H=0$ at every point.

Reversing $\vec n$ changes the sign of $H$, so the condition does not depend on the choice. When $H=0$ we have $\kappa_2=-\kappa_1$ and $K=-\kappa_1^2\le0$: a minimal surface is saddle-shaped or, where $K=0$, has both principal curvatures zero.

## Why zero mean curvature means stationary area

Let $h(u,v)$ be a smooth function that vanishes outside a compact set $D$ inside the parameter domain. Push the surface along its normal by a small amount:

$$
\vec x^t=\vec x+t\,h\,\vec n,\qquad A(t)=\text{area of }\vec x^t(D).
$$

**Theorem (first variation of area).** $A'(0)=-2\iint_D h\,H\,\dd A$. Consequently $S$ is minimal if and only if $A'(0)=0$ for every patch and every such $h$.

*Proof.* We have $\vec x^t_u=\vec x_u+t\,h_u\vec n+t\,h\,\vec n_u$, and similarly for $v$. Differentiating $\vec x_u\cdot\vec n=0$ with respect to $u$ and $v$ gives $\vec x_u\cdot\vec n_u=-L$ and $\vec x_u\cdot\vec n_v=-M$; likewise $\vec x_v\cdot\vec n_u=-M$ and $\vec x_v\cdot\vec n_v=-N$. Since $\vec n$ is orthogonal to $\vec x_u,\vec x_v$, the terms with $h_u,h_v$ enter only at order $t^2$:

$$
E^t=E-2thL+O(t^2),\quad F^t=F-2thM+O(t^2),\quad G^t=G-2thN+O(t^2).
$$

Therefore

$$
E^tG^t-(F^t)^2=EG-F^2-2th\,(EN-2FM+GL)+O(t^2)=(EG-F^2)(1-4thH)+O(t^2).
$$

The area element is the square root of this, $\sqrt{EG-F^2}\,(1-2thH)+O(t^2)$. Integrating over $D$ and differentiating at $t=0$ gives the formula. If $H=0$, then $A'(0)=0$. Conversely, if $H\neq0$ at some point, take $h=\phi H$ with $\phi\ge0$ a smooth bump around it: then $A'(0)=-2\iint\phi H^2\,\dd A<0$. $\square$

The sign has a simple meaning. If $H>0$, the surface bends on average towards $\vec n$, and pushing it that way, with $h>0$, reduces the area, just as a circle shrinks when each of its points moves towards the centre. A film with surface tension moves in this direction until $H=0$ everywhere or until something else, such as a pressure difference, holds it.

Stationary does not mean least. The theorem plays the role that $f'(x)=0$ plays for functions of one variable.

For a graph $z=\zeta(x,y)$, insert $E=1+\zeta_x^2$, $F=\zeta_x\zeta_y$, $G=1+\zeta_y^2$ and $(L,M,N)=(\zeta_{xx},\zeta_{xy},\zeta_{yy})/\sqrt{1+\zeta_x^2+\zeta_y^2}$. The condition $H=0$ becomes the **minimal surface equation**

$$
(1+\zeta_y^2)\,\zeta_{xx}-2\zeta_x\zeta_y\,\zeta_{xy}+(1+\zeta_x^2)\,\zeta_{yy}=0 .
$$

For small slopes the quadratic terms are negligible and what remains is $\zeta_{xx}+\zeta_{yy}=0$, the equation of [harmonic functions](../../analysis/complex-analysis/harmonic-functions.md).

## The catenoid and the helicoid

**Catenoid.** Rotate a positive profile $\rho(z)$ around the $z$ axis. The curvature of the meridian and that of the perpendicular section are, up to a common choice of sign,

$$
\kappa_1=\frac{\rho''}{(1+\rho'^2)^{3/2}},\qquad \kappa_2=-\frac1{\rho\sqrt{1+\rho'^2}} .
$$

So $H=0$ is equivalent to $\rho\rho''=1+\rho'^2$. To solve it, note that

$$
\frac{\dd}{\dd z}\frac{\rho}{\sqrt{1+\rho'^2}}=\frac{\rho'(1+\rho'^2-\rho\rho'')}{(1+\rho'^2)^{3/2}}=0 ,
$$

so $\rho=a\sqrt{1+\rho'^2}$ for a constant $a>0$. Inserting this in the equation gives $\rho''=\rho/a^2$, hence $\rho$ is a combination of $\cosh(z/a)$ and $\sinh(z/a)$. The relation $\rho^2-a^2\rho'^2=a^2$ then fixes it, thanks to the identity $\cosh^2-\sinh^2=1$ for [hyperbolic functions](../../calculus/functions-and-numbers/hyperbolic-functions.md):

$$
\rho(z)=a\cosh\frac{z-b}a .
$$

*Check.* Here $\sqrt{1+\rho'^2}=\cosh\frac{z-b}a$, so $\kappa_1=-\kappa_2=\dfrac1{a\cosh^2\frac{z-b}a}$, as required.

**Helicoid.** A horizontal line rotates while it climbs: $\vec x(u,v)=(u\cos v,\ u\sin v,\ cv)$ with $c\ne0$. Then $E=1$, $F=0$, $G=u^2+c^2$, and

$$
\vec n=\frac{(c\sin v,\,-c\cos v,\,u)}{\sqrt{u^2+c^2}} .
$$

Since $\vec x_{uu}=0$ and $\vec x_{vv}=(-u\cos v,-u\sin v,0)$, we find $L=0$ and $N=0$. With $F=0$ this gives $H=0$. From $\vec x_{uv}=(-\sin v,\cos v,0)$ we get $M=-c/\sqrt{u^2+c^2}$, so $K=-c^2/(u^2+c^2)^2$: the surface is most curved along its axis, and it flattens far away from it. The helicoid contains straight lines, the rotating rulings, although it is not a plane; a surface can be minimal and still carry lines through each of its points.

## Worked example: a film between two rings

Two coaxial rings of radius $1$ stand at distance $2\ell$. A catenoid symmetric between them needs $a\cosh(\ell/a)=1$. With $t=\ell/a$ this reads $\ell=t/\cosh t$, whose right side has the maximum $0.6627$, at $t\approx1.1997$. So:

- if $2\ell$ is below about $1.325$ there are two catenoids, a wide one and a narrow one;
- if $2\ell$ is above that value there is none, and a film pulled that far breaks.

The area is $\pi a^2\big(\sinh\frac{2\ell}a+\frac{2\ell}a\big)$. For distance $2\ell=1$ the solutions are $a\approx0.848$, with area $5.99$, and $a\approx0.235$, with area $6.85$. Two flat discs filling the rings have area $2\pi\approx6.28$. The narrow catenoid has $H=0$ and yet loses to the discs and to the wide catenoid. Beyond distance about $1.055$ even the wide one has more area than the discs.

![Left: the two catenoid profiles through rings of radius 1 at distance 1. Right: area against the distance of the rings, for the wide catenoid (red), the narrow one (blue) and two flat discs (dashed).](../../../figures/geometry/curves-and-surfaces/catenoids-between-rings.svg)

## Common mistakes

- **Taking "minimal" as "of least area".** The narrow catenoid is a counterexample. What is true, and not proved here, is that every small enough piece has the least area for its own boundary.
- **Confusing $H=0$ with $K=0$.** A cylinder of radius $R$ has $K=0$ but $|H|=1/(2R)$. The catenoid has $H=0$ but $K<0$.
- **Calling a bubble minimal.** A closed bubble holds a pressure difference and has constant non-zero $H$; the open film on a wire has equal pressure on both sides.
- **Looking for a closed example.** No compact surface without boundary in $\mathbb R^3$ is minimal. At a point farthest from the origin, at distance $R$, the surface lies inside the sphere of radius $R$ and touches it, so all normal curvatures have the same sign and size at least $1/R$. Then $H\ne0$.

## Where it leads

The profile of the catenoid solves a one-variable problem of the [Euler-Lagrange equation](../../analysis/variational-and-asymptotic-methods/euler-lagrange-equation.md), where the integrand is $\rho\sqrt{1+\rho'^2}$. Finding a surface of least area with a given boundary curve is the *Plateau problem*, which needs tools such as [Sobolev spaces](../../functional-analysis/operators/sobolev-spaces.md). Coordinates in which the position functions are harmonic link the subject with complex analysis and produce many further examples.
