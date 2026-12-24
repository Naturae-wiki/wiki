---
id: mechanics/hamiltonian-mechanics/legendre-transform
title: Legendre transform
summary: A transformation that swaps a function's variable for its slope, taking the Lagrangian to the Hamiltonian.
prerequisites: [mechanics/lagrangian-mechanics/lagranges-equations]
tags: [legendre-transform, hamiltonian, convexity]
aliases: [trasformata di Legendre]
references:
  - title: "Legendre transformation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Legendre_transformation"
    license: "CC-BY-SA-4.0"
    note: "Definition as a maximum over x, the involution property, and the opposite sign convention of thermodynamics."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Some quantities are easier to control through a slope than through the variable itself. In mechanics the momentum, the slope of the Lagrangian with respect to velocity, is often a better variable than the velocity; in thermodynamics the temperature, the slope of the energy with respect to entropy, is easier to fix than the entropy. The **Legendre transform** rewrites a function in terms of its slope without losing any information. The picture to keep in mind is that a convex curve can be described in two ways: as a set of points, or as the set of its tangent lines. The transform goes from the first description to the second, and in mechanics it leads from the Lagrangian to the Hamiltonian.

## Points or tangent lines

Let $f(x)$ be smooth and strictly convex, with $f''(x)>0$. Its slope

$$
p=f'(x)
$$

then increases steadily with $x$, so each slope occurs at only one point, and the relation can be inverted to give $x(p)$. It is tempting simply to substitute $x(p)$ into $f$ and keep $f(x(p))$ as the new function. That loses information: the curves $f(x)$ and $f(x-a)$, shifted sideways, have the same height at the same slope, so the shift $a$ could never be recovered.

What does fix the curve is each tangent line, meaning its slope together with its intercept. The tangent at $x$ passes through $(x,f(x))$ with slope $p$, so it meets the vertical axis at $f(x)-p\,x$. The **Legendre transform** is minus this intercept, written as a function of the slope:

$$
g(p)=p\,x(p)-f\big(x(p)\big).
$$

If $x$ and $f$ carry units, $p$ has the units of $f/x$ and $g$ has the units of $f$. The same number is also the largest vertical gap between the straight line $px$ and the curve,

$$
g(p)=\max_x\,\big[\,px-f(x)\,\big],
$$

since setting the derivative of the bracket to zero gives $p=f'(x)$, and the second derivative $-f''<0$ makes it a maximum. The figure shows both readings.

![The Legendre transform of the exponential function. Left: the tangent at x (dashed) has slope p and meets the vertical axis at −g(p); the same length g(p) is the gap between the line px (dotted) and the curve at x. Right: the transform g(p), whose tangent has slope x and meets the vertical axis at −f(x). The two curves play symmetric roles.](../../../figures/mechanics/hamiltonian-mechanics/legendre-tangent-intercept.svg)

## The transform undoes itself

Differentiate $g(p)=p\,x(p)-f(x(p))$ with the product and chain rules:

$$
g'(p)=x+p\,x'(p)-f'(x)\,x'(p)=x ,
$$

because $f'(x)=p$ makes the last two terms cancel. So the slope of $g$ is the old variable. Transforming $g$ in turn gives $x\,p-g(p)=x\,p-(p\,x-f)=f(x)$: a second transform returns the original function, which proves that nothing was lost. Differentiating once more,

$$
g''(p)=\frac{\dd x}{\dd p}=\frac{1}{f''(x)}>0 ,
$$

so $g$ is convex too, and a sharply curved $f$ has a gently curved transform.

**Example.** For $f(x)=x^2$, $p=2x$ and $g(p)=p\cdot\tfrac p2-\tfrac{p^2}4=\tfrac{p^2}4$. At $x=3$: $p=6$, $px-f=18-9=9$ and $p^2/4=9$.

**Example.** For the curve in the figure, $f(x)=e^x$, $p=e^x$, so $x=\ln p$ and $g(p)=p\ln p-p$. At $x=1.5$, $p=f=4.482$ and $g=1.5\times4.482-4.482=2.241$. The maximum property can be tested with neighbouring points at the same $p$: $px-f(x)$ equals $1.763$ at $x=1$ and $1.574$ at $x=2$, both smaller than $2.241$.

Because $g(p)$ is a maximum over $x$, the inequality $px\le f(x)+g(p)$ holds for every pair $x$, $p$, with equality only when $p$ is the slope at $x$. It is called the Fenchel–Young inequality. In the first example it says $px\le x^2+p^2/4$, which is just $(x-p/2)^2\ge0$. Matched pairs, in which each variable is the slope belonging to the other, are the ones that describe an actual state in mechanics or thermodynamics.

## Several variables and spectators

For $f(x_1,\dots,x_n;\lambda)$ let $p_i=\partial f/\partial x_i$, and suppose these relations can be solved for the $x_i$. Locally this is guaranteed when the Hessian matrix $\partial^2f/\partial x_i\partial x_j$ has non-zero determinant. The parameter $\lambda$ is a spectator, not transformed. Define $g(p;\lambda)=\sum_ip_ix_i-f$ and take its differential:

$$
\dd g=\sum_i\big(p_i\,\dd x_i+x_i\,\dd p_i\big)-\sum_i\frac{\partial f}{\partial x_i}\,\dd x_i-\frac{\partial f}{\partial\lambda}\,\dd\lambda
=\sum_ix_i\,\dd p_i-\frac{\partial f}{\partial\lambda}\,\dd\lambda .
$$

The $\dd x_i$ terms cancel by the definition of $p_i$. Reading off the coefficients,

$$
\frac{\partial g}{\partial p_i}=x_i,\qquad \left.\frac{\partial g}{\partial\lambda}\right|_p=-\left.\frac{\partial f}{\partial\lambda}\right|_x .
$$

The derivative with respect to a spectator just changes sign. Note what is held fixed on each side: $p$ on the left, $x$ on the right.

Thermodynamics uses the same operation with the opposite overall sign. From the internal energy $U(S,V)$, whose slope in the entropy $S$ is the temperature $T$, one forms the [Helmholtz free energy](../../thermodynamics/thermodynamic-potentials/helmholtz-free-energy.md) $F(T,V)=U-TS$, which is minus the transform defined here.

## From the Lagrangian to the Hamiltonian

Take $f=L(q,\dot q,t)$, the [Lagrangian](../lagrangian-mechanics/principle-of-least-action.md) in joules. Transform in the generalized velocities $\dot q_i$ and leave the coordinates $q_i$ and the time $t$ as spectators. The slopes are the generalized momenta $p_i=\partial L/\partial\dot q_i$, and the transform is the **Hamiltonian**

$$
H(q,p,t)=\sum_ip_i\dot q_i-L ,\qquad \dot q_i=\dot q_i(q,p,t).
$$

The rules above give $\partial H/\partial p_i=\dot q_i$ and $\partial H/\partial q_i=-\partial L/\partial q_i$. By [Lagrange's equations](../lagrangian-mechanics/lagranges-equations.md) the second is $-\dot p_i$ along a motion, and the pair becomes [Hamilton's equations](hamiltons-equations.md).

**A particle in a potential.** For $L=\tfrac12m\dot q^2-V(q)$, $p=m\dot q$ and

$$
H=p\cdot\frac pm-\frac{p^2}{2m}+V=\frac{p^2}{2m}+V(q).
$$

With $m=2\unit{kg}$ and $\dot q=3\unit{m/s}$, $p=6\unit{kg\,m/s}$ and $p^2/2m=9\unit J$, equal to $\tfrac12m\dot q^2$.

**A fast particle.** The quadratic case hides the difference between $L$ and $H$, since kinetic energy appears in both. A free relativistic particle of speed $v$ has $L=-mc^2\sqrt{1-v^2/c^2}$. Its momentum is $p=\partial L/\partial v=\gamma mv$ with $\gamma=1/\sqrt{1-v^2/c^2}$, and

$$
H=\gamma mv^2+\frac{mc^2}{\gamma}=\gamma mc^2\left(\frac{v^2}{c^2}+1-\frac{v^2}{c^2}\right)=\gamma mc^2 .
$$

For an electron, $mc^2=0.511\unit{MeV}$, at $v=0.6c$: $\gamma=1.25$, $L=-0.409\unit{MeV}$, $pv=0.230\unit{MeV}$, and $H=0.230+0.409=0.639\unit{MeV}=1.25\times0.511\unit{MeV}$, the total energy.

**Dimensional check.** A momentum times a velocity has dimensions $[M][L]^2[T]^{-2}$ in the translational case. For any generalized coordinate, $p_i\dot q_i$ has the dimensions of the Lagrangian by construction, so $H$ is always an energy.

## Common mistakes and limits

- **Leaving velocities in $H$.** The expression $\sum p_i\dot q_i-L$ written with $\dot q$ is the [energy function](../lagrangian-mechanics/energy-function.md). It becomes the Hamiltonian only after every $\dot q_i$ is replaced by its expression in $q$ and $p$; the derivative rules fail otherwise.
- **Assuming $H=T+V$.** The definition is $\sum p_i\dot q_i-L$. It equals the total energy in common cases, but not in all, for example with coordinates tied to a driven frame.
- **Slopes that cannot be inverted.** If $L$ is linear in some velocity, $p$ does not depend on that velocity and $\dot q(p)$ does not exist. Such singular Lagrangians need the theory of constrained Hamiltonian systems.
- **Functions that are not convex.** The slope then repeats and $x(p)$ has several branches. The maximum definition still gives a single function, but transforming twice returns the convex envelope of $f$, not $f$ itself.

## Connections

This page builds on [Lagrange's equations](../lagrangian-mechanics/lagranges-equations.md), which supply the momenta. Next come [Hamilton's equations](hamiltons-equations.md), the dynamics in the new variables. The same transform links the four types of [generating functions](generating-functions.md), and in thermodynamics it produces [enthalpy](../../thermodynamics/thermodynamic-potentials/enthalpy.md) and the [Gibbs free energy](../../thermodynamics/thermodynamic-potentials/gibbs-free-energy.md).
