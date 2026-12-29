---
id: geometry/curves-and-surfaces/curves-in-space
title: "Curves in space"
summary: "Arc length, curvature and torsion, and the frame that turns along a curve."
prerequisites: [geometry/vector-algebra/vector-functions-of-a-scalar, calculus/integrals/areas-volumes-and-arc-length]
tags: [curvature, torsion, frenet-frame]
aliases: [curve nello spazio, curvatura e torsione, triedro di Frenet]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Frenet–Serret formulas"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Frenet%E2%80%93Serret_formulas"
    license: "CC-BY-SA-4.0"
    note: "Definitions of T, N, B, non-degeneracy hypothesis, meaning of curvature and torsion, congruence theorem, helix. The formulas themselves are derived on this page."
---
Drive along a mountain road and two things can happen to your direction of travel. The road can bend, and the plane in which it bends can itself tilt. The first effect is measured by a number called **curvature**, the second by a number called **torsion**. Both are read off from three perpendicular unit vectors carried along the curve, and, as long as the first never vanishes, together they determine the shape of the curve completely, apart from its position in space.

## Arc length as the natural parameter

A **regular curve** is a map $\vec r:I\to\mathbb R^3$ on an interval $I$, here with three continuous derivatives, such that $\vec r\,'(t)\ne\vec 0$ for every $t$. The length travelled from $t_0$ is the [arc length](../../calculus/integrals/areas-volumes-and-arc-length.md)
$$
s(t)=\int_{t_0}^{t}|\vec r\,'(\tau)|\,\dd\tau .
$$
Its derivative is the speed $v(t)=|\vec r\,'(t)|>0$, so $s$ is strictly increasing and has a differentiable inverse $t(s)$. Using $s$ as the parameter, the chain rule gives
$$
\frac{\dd\vec r}{\dd s}=\frac{\vec r\,'(t)}{v(t)},\qquad \left|\frac{\dd\vec r}{\dd s}\right|=1 .
$$
Every regular curve can therefore be traversed at unit speed. This removes the accident of how fast somebody happened to move and leaves the geometry. Below, a dot means $\dd/\dd s$ and a prime means $\dd/\dd t$.

## The moving frame

The **unit tangent** is $\vec T=\dot{\vec r}$. The **curvature** is $\kappa=|\dot{\vec T}|\ge0$, the rate at which the direction turns per unit length. Since $\vec T$ has constant length, [its derivative is perpendicular to it](../vector-algebra/vector-functions-of-a-scalar.md). Assume from now on that $\kappa>0$ everywhere. Then we can define the **principal normal** and the **binormal**
$$
\vec N=\frac{\dot{\vec T}}{\kappa},\qquad \vec B=\vec T\times\vec N .
$$
The triple $(\vec T,\vec N,\vec B)$ is a right-handed orthonormal basis at each point, the **Frenet frame**. The plane through the point spanned by $\vec T$ and $\vec N$ is the osculating plane, the plane in which the curve is bending at that moment.

**Frenet–Serret formulas.** If $\kappa>0$, there is a function $\tau(s)$, the **torsion**, such that
$$
\dot{\vec T}=\kappa\vec N,\qquad \dot{\vec N}=-\kappa\vec T+\tau\vec B,\qquad \dot{\vec B}=-\tau\vec N .
$$

*Proof.* The first formula is the definition of $\vec N$. For the third, differentiate the [cross product](../vector-algebra/cross-product.md):
$$
\dot{\vec B}=\dot{\vec T}\times\vec N+\vec T\times\dot{\vec N}=\kappa\,\vec N\times\vec N+\vec T\times\dot{\vec N}=\vec T\times\dot{\vec N} .
$$
So $\dot{\vec B}$ is perpendicular to $\vec T$. It is also perpendicular to $\vec B$, which has constant length. Hence it is a multiple of $\vec N$, and we call the coefficient $-\tau$. For the second formula write $\vec N=\vec B\times\vec T$ and differentiate:
$$
\dot{\vec N}=-\tau\,\vec N\times\vec T+\vec B\times\kappa\vec N=\tau\vec B-\kappa\vec T,
$$
because $\vec N\times\vec T=-\vec B$ and $\vec B\times\vec N=-\vec T$. $\blacksquare$

## Formulas for any parameter

Curves are rarely given by arc length, so we express $\kappa$ and $\tau$ through derivatives in $t$. Since $\dd/\dd t=v\,\dd/\dd s$,
$$
\vec r\,'=v\vec T,\qquad \vec r\,''=v'\vec T+\kappa v^2\vec N,\qquad \vec r\,'\times\vec r\,''=\kappa v^3\vec B .
$$
Differentiating $\vec r\,''$ once more, the terms $v'\vec T$ and $(\kappa v^2)'\vec N$ produce nothing along $\vec B$, while $\kappa v^2\,\vec N{}'=\kappa v^3(-\kappa\vec T+\tau\vec B)$ does. So the component of $\vec r\,'''$ along $\vec B$ is $\kappa\tau v^3$, and $(\vec r\,'\times\vec r\,'')\cdot\vec r\,'''=\kappa^2\tau v^6$. Therefore
$$
\kappa=\frac{|\vec r\,'\times\vec r\,''|}{|\vec r\,'|^3},\qquad
\tau=\frac{(\vec r\,'\times\vec r\,'')\cdot\vec r\,'''}{|\vec r\,'\times\vec r\,''|^2} .
$$
The condition $\kappa>0$ says exactly that $\vec r\,'$ and $\vec r\,''$ are not parallel. The expression for $\vec r\,''$ is the splitting of acceleration into its [tangential and normal parts](../../mechanics/kinematics/tangential-and-normal-acceleration.md).

**Example: a helix.** Let $\vec r(t)=(3\cos t,\,3\sin t,\,4t)$. Then
$$
\vec r\,'=(-3\sin t,3\cos t,4),\quad \vec r\,''=(-3\cos t,-3\sin t,0),\quad \vec r\,'\times\vec r\,''=(12\sin t,-12\cos t,9),
$$
so the speed is $5$, one turn has length $10\pi\approx31.4$, and $|\vec r\,'\times\vec r\,''|=15$. With $\vec r\,'''=(3\sin t,-3\cos t,0)$ the triple product is $36$. Hence
$$
\kappa=\frac{15}{125}=\frac{3}{25},\qquad \tau=\frac{36}{225}=\frac{4}{25} .
$$
The same calculation for radius $a>0$ and rise $b$ per radian gives $\kappa=a/(a^2+b^2)$ and $\tau=b/(a^2+b^2)$. As a check, $b=0$ is a circle, with $\kappa=1/a$ and $\tau=0$. Changing the sign of $b$ produces the mirror image, and changes the sign of $\tau$ but not of $\kappa$.

![The helix with radius 3 and rise 4 per radian, seen obliquely, with its Frenet frame at two points. The normal N points to the axis (dashed), and the whole frame turns as it advances. The three arrows are three units long before projection.](../../../figures/geometry/curves-and-surfaces/helix-frenet-frame.svg)

**Example: the twisted cubic.** For $\vec r(t)=(t,t^2,t^3)$ at $t=0$ the derivatives are $(1,0,0)$, $(0,2,0)$ and $(0,0,6)$, so $\kappa=2$ and $\tau=12/4=3$. At $t=1$ one finds $\kappa=\sqrt{76}/14^{3/2}\approx0.166$ and $\tau=12/76\approx0.158$. Curvature and torsion usually vary from point to point; on the helix they happen to be constant.

## What torsion and curvature determine

**Plane curves.** A curve with $\kappa>0$ lies in a plane if and only if $\tau=0$ everywhere. If $\tau=0$, then $\dot{\vec B}=\vec 0$, so $\vec B$ is constant and $\frac{\dd}{\dd s}(\vec r\cdot\vec B)=\vec T\cdot\vec B=0$. Thus $\vec r\cdot\vec B$ is constant, which is the equation of a plane. Conversely, if $\vec r\cdot\vec m$ is constant for a unit vector $\vec m$, differentiating twice gives $\vec T\cdot\vec m=0$ and $\kappa\vec N\cdot\vec m=0$. So $\vec B=\pm\vec m$, constant by continuity, and $\tau=0$.

**Congruence theorem.** Two unit-speed curves on the same interval, with the same functions $\kappa>0$ and $\tau$, differ by a rotation followed by a translation.

*Proof.* Choose the rotation and translation that bring the point and the frame of the second curve at one chosen parameter value $s_0$ onto those of the first. This does not alter $\kappa$ or $\tau$. Call the frames $(\vec T,\vec N,\vec B)$ and $(\vec T_*,\vec N_*,\vec B_*)$ and set $f=\vec T\cdot\vec T_*+\vec N\cdot\vec N_*+\vec B\cdot\vec B_*$. By the Frenet–Serret formulas
$$
\begin{aligned}
\dot f={}&\kappa(\vec N\cdot\vec T_*+\vec T\cdot\vec N_*)+(-\kappa\vec T+\tau\vec B)\cdot\vec N_*\\
&+\vec N\cdot(-\kappa\vec T_*+\tau\vec B_*)-\tau(\vec N\cdot\vec B_*+\vec B\cdot\vec N_*)=0 .
\end{aligned}
$$
At $s_0$ we have $f=3$, so $f=3$ always. Each of the three dot products is at most $1$, so each equals $1$, and in particular $\vec T=\vec T_*$. The two curves have the same velocity everywhere and the same point at $s_0$, so they coincide. $\blacksquare$

There is also an existence statement, which we quote without proof: any continuously differentiable $\kappa>0$ and continuous $\tau$ on an interval come from some curve. The frame is found by solving the Frenet–Serret formulas as a [linear system of differential equations](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md). One consequence of the congruence theorem is that a curve with constant $\kappa>0$ and constant $\tau$ is an arc of a helix, or of a circle if $\tau=0$: take $a=\kappa/(\kappa^2+\tau^2)$ and $b=\tau/(\kappa^2+\tau^2)$ in the example above.

## Common mistakes

- **Forgetting that $\kappa>0$ is needed.** Where $\kappa=0$ the normal is undefined, and conclusions about torsion can fail. Take $\vec r(t)=(t,e^{-1/t^2},0)$ for $t<0$, $\vec r(0)=\vec 0$, and $\vec r(t)=(t,0,e^{-1/t^2})$ for $t>0$. This curve is infinitely differentiable and has $\tau=0$ wherever torsion is defined, yet it does not lie in one plane. The curvature vanishes at $t=0$, and there the curve changes planes.
- **Using $|\vec r\,''|$ as the curvature.** That is right at unit speed. For the helix above $|\vec r\,''|=3$, not $3/25$.
- **Mixing sign conventions.** Some books write $\dot{\vec B}=+\tau\vec N$, which reverses the sign of every torsion.

## Where it leads

On a curved surface, the bending of a curve splits into a part forced by the surface and a part belonging to the curve itself. The first step is to measure lengths on the surface, with the [first fundamental form](first-fundamental-form.md). The bending forced by the surface leads to [Gaussian curvature](gaussian-curvature.md), and curves that have no bending of their own are the [geodesics](geodesics-on-surfaces.md).
