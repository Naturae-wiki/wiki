---
id: differential-equations/ordinary-differential-equations/stability-of-ode-solutions
title: Stability of ODE solutions
summary: Classification of fixed points and the behavior of nearby solutions via linearization and Lyapunov ideas.
prerequisites: [differential-equations/ordinary-differential-equations/linear-systems-of-odes]
tags: [ode, stability, fixed-points, linearization]
aliases: [stabilità delle soluzioni di equazioni differenziali, stabilità di Lyapunov]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Lyapunov stability"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lyapunov_stability"
    license: "CC-BY-SA-4.0"
    note: "Definitions of Lyapunov, asymptotic and exponential stability; the direct method; Jacobian eigenvalue criterion; Lyapunov's 1892 thesis."
---

Often one does not need the full solution of an ODE, only the answer to a simpler question: if the system is nudged a little, does it come back, stay nearby, or run away? A pencil balanced on its tip and a pencil lying on a table both satisfy the equations of equilibrium, but only one of them is ever observed. Stability analysis makes this distinction precise. The picture to keep in mind is a bundle of neighbouring solutions: a solution is stable if the bundle around it stays thin, and unstable if the bundle fans out. The theory was laid down by Aleksandr Lyapunov in his 1892 thesis, and his two methods, linearisation and what are now called Lyapunov functions, are still the main tools.

## Stability of a solution

Consider $\dot{\vec x}=\vec f(\vec x,t)$ and a particular solution $\vec\phi(t)$. It is **stable** (in the sense of Lyapunov) if for every tolerance $\varepsilon>0$ there is a $\delta>0$ such that every solution with $|\vec x(t_0)-\vec\phi(t_0)|<\delta$ satisfies $|\vec x(t)-\vec\phi(t)|<\varepsilon$ for all $t\ge t_0$. It is **asymptotically stable** if, in addition, $|\vec x(t)-\vec\phi(t)|\to0$ as $t\to\infty$ for all starting points close enough, and **exponentially stable** if the distance decays at least like $Ce^{-\alpha t}$ with $\alpha>0$. Otherwise it is **unstable**.

The most important special case is an equilibrium of an autonomous system $\dot{\vec x}=\vec f(\vec x)$, where $\vec f$ does not depend explicitly on time: a fixed point $\vec x_*$ with $\vec f(\vec x_*)=\vec0$ and $\vec\phi(t)=\vec x_*$. The rest of this page concentrates on that case. Two one-dimensional examples show the definitions at work. For $\dot x=-x$ every solution $x_0e^{-t}$ approaches every other one: the zero solution is exponentially stable. For $\dot x=x$ two solutions starting $0.001$ apart are $0.001\,e^{t}$ apart later, about $22$ after $t=10$: every solution is unstable, including the equilibrium $x=0$.

## Linear systems

For a linear system $\dot{\vec x}=A\vec x$ with constant matrix $A$, the difference of two solutions is again a solution, so all solutions share the stability of the zero solution. The solutions are built from $e^{\lambda t}$ for the eigenvalues $\lambda$ of $A$, multiplied by powers of $t$ when $A$ cannot be diagonalised (see [linear systems of ODEs](linear-systems-of-odes.md)). Hence:

- if every eigenvalue has $\operatorname{Re}\lambda<0$, the origin is asymptotically (indeed exponentially) stable;
- if some eigenvalue has $\operatorname{Re}\lambda>0$, it is unstable;
- if the largest real part is exactly $0$, the origin is stable when each eigenvalue on the imaginary axis has as many independent eigenvectors as its multiplicity, and unstable otherwise.

The last clause matters. For $\dot x=y$, $\dot y=0$ both eigenvalues are $0$, but there is only one eigenvector, and the solution $x=x_0+y_0t$, $y=y_0$ drifts away linearly: unstable, even though no eigenvalue has positive real part. Since $\operatorname{tr}A=\sum\lambda$, a positive trace forces at least one eigenvalue with positive real part, which is another way to spot instability; by Liouville's formula (see *[Wronskian](wronskian.md)*) a positive trace also means that phase-space volumes grow.

## Linearisation

Near a fixed point write $\vec x=\vec x_*+\vec\eta$ with $\vec\eta$ small. Expanding $\vec f$ in a Taylor series and using $\vec f(\vec x_*)=\vec0$,

$$
\dot{\vec\eta}=J\vec\eta+O(|\vec\eta|^2),\qquad J_{ij}=\left.\frac{\partial f_i}{\partial x_j}\right|_{\vec x_*}.
$$

Dropping the quadratic terms gives a linear system with matrix $J$, the Jacobian. Lyapunov's linearisation theorem says that the conclusion of the linear analysis carries over to the nonlinear system in the two clear-cut cases: all $\operatorname{Re}\lambda<0$ means asymptotically stable, any $\operatorname{Re}\lambda>0$ means unstable. The reason is that near $\vec x_*$ the quadratic terms are smaller than the linear ones by a factor $|\vec\eta|$, so they cannot overturn an exponential trend. When the largest real part is zero, the linear terms produce no trend at all, and the neglected nonlinear terms decide.

In the plane the eigenvalues follow from $\tau=\operatorname{tr}J$ and $\Delta=\det J$ as $\lambda=\tfrac12\big(\tau\pm\sqrt{\tau^2-4\Delta}\big)$. $\Delta<0$ gives a saddle (unstable); $\Delta>0$ gives a node or a spiral, stable if $\tau<0$ and unstable if $\tau>0$; $\tau=0<\Delta$ gives a linear centre, the inconclusive case. The geometry of these portraits is drawn out in *[Fixed points](../../mechanics/nonlinear-dynamics-and-chaos/fixed-points.md)*. For example the damped pendulum $\ddot\theta+\gamma\dot\theta+\omega_0^2\sin\theta=0$ with $\gamma=1\unit{s^{-1}}$ and $\omega_0=2\unit{s^{-1}}$ has, at the bottom, $J=\begin{pmatrix}0&1\\-4&-1\end{pmatrix}$ in SI units, $\lambda=-\tfrac12\pm\tfrac i2\sqrt{15}\unit{s^{-1}}$: a stable spiral. At the top, $\Delta=-4\unit{s^{-2}}<0$: a saddle, so the inverted pendulum is unstable.

## Lyapunov's direct method

Suppose a function $V(\vec x)$ has a strict minimum at $\vec x_*$ (take $V(\vec x_*)=0$) and does not increase along solutions:

$$
\dot V=\nabla V\cdot\vec f\le0\quad\text{near }\vec x_* .
$$

Then $\vec x_*$ is stable. **Proof sketch.** For small $c>0$ the region $V<c$ is a small neighbourhood of $\vec x_*$. A solution that starts inside it can never cross the boundary $V=c$, since that would need $V$ to increase. Choosing $c$ small enough fits this region inside any ball of radius $\varepsilon$, and a ball of radius $\delta$ fits inside the region. If moreover $\dot V<0$ everywhere except at $\vec x_*$, then $V$ keeps decreasing towards $0$ and the fixed point is asymptotically stable. No solution of the ODE is needed: this is why the method is called direct. For mechanical systems the energy is the natural candidate, and friction makes it decrease.

## Worked example: when linearisation fails

Compare the two systems

$$
\dot x=-y+s\,x^3,\qquad \dot y=x+s\,y^3,\qquad s=\pm1 .
$$

Both have the fixed point $(0,0)$ with $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, eigenvalues $\pm i$: a linear centre, with circular orbits. Take $V=x^2+y^2=r^2$. Then

$$
\dot V=2x\dot x+2y\dot y=2s\,(x^4+y^4).
$$

For $s=-1$, $\dot V<0$ away from the origin, so the origin is asymptotically stable; for $s=+1$, $V$ grows and the origin is unstable. The rate can be estimated. With $x=r\cos\theta$, $y=r\sin\theta$ this gives $\dot r=s\,r^3(\cos^4\theta+\sin^4\theta)$. The angle turns at about one radian per unit time, and the average of $\cos^4\theta+\sin^4\theta$ over a turn is $\tfrac34$, so $\dfrac{\dd}{\dd t}(r^{-2})\approx-\tfrac32s$, that is

$$
r(t)\approx\big(r_0^{-2}-\tfrac32\,s\,t\big)^{-1/2}.
$$

For the stable case starting at $r_0=1$, a numerical integration gives $r=0.2494$ at $t=10$ and $r=0.1473$ at $t=30$, against $0.2500$ and $0.1474$ from the formula. The decay is algebraic, like $t^{-1/2}$, not exponential: the origin is asymptotically but not exponentially stable. For the unstable case starting at $r_0=0.2$, the formula predicts that $r$ blows up near $t=2/(3r_0^2)\approx16.7$; the integration gives $r=0.318$ at $t=10$, matching $(25-15)^{-1/2}=0.316$. The figure shows both orbits.

![Left: phase-plane orbits of the two systems, one spiralling slowly into the origin and one spiralling out, with the circle of the linear centre for comparison. Right: the distance from the origin against time, with the averaged formula as markers](../../../figures/differential-equations/ordinary-differential-equations/nonlinear-centre-stability.svg)

The same lesson in one dimension: $\dot x=-x^3$ and $\dot x=x^3$ both have $f'(0)=0$, yet the first is asymptotically stable and the second unstable. For $\dot x=x-x^3$, by contrast, $f'=1-3x^2$ settles the question: $f'(0)=1$ (unstable), $f'(\pm1)=-2$ (stable).

## Checks and common mistakes

**Dimensional check.** In $\dot{\vec\eta}=J\vec\eta$ the entries of $J$, and so the eigenvalues, have dimensions $[T]^{-1}$ when each variable is measured in its own units; $1/|\operatorname{Re}\lambda|$ is the time over which perturbations grow or shrink by a factor $e$. For the pendulum above it is $2\unit{s}$.

**Limiting case.** With $\gamma=0$ the pendulum has $\tau=0$ at the bottom: a centre. The conserved energy $E=\tfrac12\dot\theta^2+\omega_0^2(1-\cos\theta)$ is a Lyapunov function with $\dot E=0$, which proves stability without asymptotic stability, as for a frictionless swing.

Common mistakes:

- **Trusting a centre.** Purely imaginary eigenvalues say nothing about the nonlinear system, as the worked example shows.
- **Reading $\dot V\le0$ as asymptotic stability.** For the damped pendulum $\dot E=-\gamma\dot\theta^2$, which vanishes whenever $\dot\theta=0$ at any angle. The direct method with $E$ then proves only stability; the convergence that the eigenvalues show needs a sharper argument (LaSalle's invariance principle) or a better $V$.
- **Confusing local and global.** Linearisation and a local $V$ describe only a neighbourhood. For $\dot x=x-x^3$ the point $x=1$ is stable, but a start at $x=-0.5$ goes to $-1$.
- **Mixing up notions of stability.** Stability of a solution is a property of the ODE. Stability of a numerical method, discussed in *[Numerical integration of ODEs](../../numerical-analysis/differential-equations/numerical-integration-of-odes.md)*, is a property of the algorithm.

## Connections

The analysis rests on [linear systems of ODEs](linear-systems-of-odes.md), whose eigenvalues control linearised motion. Its geometric side is developed in *[Phase space](../../mechanics/nonlinear-dynamics-and-chaos/phase-space.md)* and *[Fixed points](../../mechanics/nonlinear-dynamics-and-chaos/fixed-points.md)*. The stability of periodic orbits leads to *[Limit cycles](../../mechanics/nonlinear-dynamics-and-chaos/limit-cycles.md)*, changes of stability as a parameter varies are *[Bifurcations](../../mechanics/nonlinear-dynamics-and-chaos/bifurcations.md)*, and the exponential separation of neighbouring solutions in chaotic motion is measured by *[Lyapunov exponents](../../mechanics/nonlinear-dynamics-and-chaos/lyapunov-exponents.md)*.
