---
id: differential-equations/ordinary-differential-equations/wronskian
title: Wronskian
summary: A determinant that tests linear independence of solutions of a linear ODE and enters reduction of order.
prerequisites: [differential-equations/ordinary-differential-equations/second-order-linear-odes]
tags: [ode, linear-independence, reduction-of-order]
aliases: [wronskiano, determinante wronskiano]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Wronskian"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Wronskian"
    license: "CC-BY-SA-4.0"
    note: "Definition, Wroński (1812) and Muir's naming (1882), Peano's counterexample, link to Abel's identity."
---

A second-order linear ODE has a two-dimensional space of solutions, so to write the general solution you need two solutions that are genuinely different: neither may be a constant multiple of the other. The Wronskian is the tool that checks this. It is a determinant built from the solutions and their derivatives, and it has a striking property: for solutions of the same linear equation it can be computed, up to a constant factor, from the equation alone, before the solutions are known. The picture to keep in mind is geometric. Each solution traces a point $(y,y')$ in the phase plane, and the Wronskian is the signed area of the parallelogram spanned by two such points. Two solutions are independent exactly when that area is not zero. The determinant was introduced by Józef Hoene-Wroński in 1812 and named after him by Thomas Muir in 1882. It is used throughout the theory of [second-order linear ODEs](second-order-linear-odes.md).

## Definition

For two differentiable functions $y_1(x)$ and $y_2(x)$ the Wronskian is

$$
W(y_1,y_2)(x)=\begin{vmatrix}y_1&y_2\\y_1'&y_2'\end{vmatrix}=y_1y_2'-y_2y_1'
$$

For $n$ functions that are $n-1$ times differentiable it is the $n\times n$ determinant whose first row holds the functions, the second their first derivatives, and so on up to the derivatives of order $n-1$. For example $W(1,e^x,e^{-x})=2$, a constant.

If $y_1,y_2$ have dimensions $[Y]$ and $x$ has dimensions $[X]$, then $W$ has dimensions $[Y]^2[X]^{-1}$. Swapping the two functions changes the sign of $W$, and multiplying one of them by a constant multiplies $W$ by that constant, as for any determinant. Where $y_1\neq0$ there is a useful rewriting: $W=y_1^2\,(y_2/y_1)'$. So $W\equiv0$ on an interval where $y_1$ has no zeros means that $y_2/y_1$ is constant there, which is the familiar idea of proportional functions.

## Independence of solutions

Let $y_1,y_2$ solve $y''+p(x)y'+q(x)y=0$ on an interval $I$ where $p,q$ are continuous. Then exactly one of two things happens:

- $W(x)=0$ for every $x$ in $I$, and the solutions are linearly dependent;
- $W(x)\neq0$ for every $x$ in $I$, and the solutions are independent and form a basis: every solution is $c_1y_1+c_2y_2$.

**Proof.** If $c_1y_1+c_2y_2=0$ with $c_1,c_2$ not both zero, differentiating gives $c_1y_1'+c_2y_2'=0$, so the matrix of the definition has a non-trivial null vector at every $x$ and $W\equiv0$. Conversely, suppose $W(x_0)=0$ at a single point $x_0$. Then the linear system $c_1y_1(x_0)+c_2y_2(x_0)=0$, $c_1y_1'(x_0)+c_2y_2'(x_0)=0$ has a non-trivial solution $(c_1,c_2)$. The function $u=c_1y_1+c_2y_2$ solves the ODE with $u(x_0)=u'(x_0)=0$. The zero function solves the same initial value problem, and by the existence and uniqueness theorem for linear ODEs with continuous coefficients $u\equiv0$: the solutions are dependent. So a zero at one point forces a zero everywhere.

In practice this means you may test independence at whichever point is most convenient, often where the initial conditions are given. Abel's identity below gives a second proof, since an exponential never vanishes.

## Abel's identity

Differentiate $W=y_1y_2'-y_2y_1'$. The terms $y_1'y_2'$ cancel, leaving $W'=y_1y_2''-y_2y_1''$. Now use the equation to replace each second derivative, $y_i''=-py_i'-qy_i$:

$$
W'=y_1(-py_2'-qy_2)-y_2(-py_1'-qy_1)=-p\,(y_1y_2'-y_2y_1')=-p\,W .
$$

The $q$ terms cancel, and the result is a first-order linear equation for $W$ alone, solved by

$$
W(x)=W(x_0)\exp\!\left(-\int_{x_0}^xp(t)\,\dd t\right)
$$

So $W$ is fixed, up to one constant, by the coefficient $p$ of $y'$ alone. If $p=0$ the Wronskian is constant, as for the oscillator equation $y''+\omega^2y=0$.

The same argument works in higher order. For $y^{(n)}+p_{n-1}(x)y^{(n-1)}+\dots+p_0(x)y=0$ one finds $W'=-p_{n-1}W$. Written as a [linear system](linear-systems-of-odes.md) $\dot{\vec x}=A(t)\vec x$, the Wronskian becomes the determinant of a matrix whose columns are solutions, and the identity reads $W'=(\operatorname{tr}A)\,W$, often called Liouville's formula. The trace of the matrix measures how fast volumes in phase space grow or shrink.

## The Wronskian as a phase-space area

The figure shows this for a damped oscillator $\ddot y+2\gamma\dot y+\omega_0^2y=0$ with $\gamma=\omega_0/4$. The two solutions $y_1=e^{-\gamma t}\cos\omega t$ and $y_2=e^{-\gamma t}\sin\omega t$, with $\omega=\sqrt{\omega_0^2-\gamma^2}$, are drawn as vectors $(y,\dot y)$ at three times. The parallelogram they span rotates and shrinks, and its area is $W=\omega e^{-2\gamma t}$, exactly what Abel's identity predicts with $p=2\gamma$. Numerically, with $\omega_0=1\unit{s^{-1}}$: $W(0)=\omega=0.968\unit{s^{-1}}$ and $W(2\unit{s})=0.968\,e^{-1}\unit{s^{-1}}=0.356\unit{s^{-1}}$. Damping squeezes phase-space areas; without damping ($\gamma=0$) the area is conserved, which is the one-dimensional case of *Liouville's theorem*.

![Left: the phase-plane vectors of two damped-oscillator solutions at three times, spanning parallelograms that shrink. Right: the Wronskian computed as a determinant (circles) on the exponential decay predicted by Abel's identity](../../../figures/differential-equations/ordinary-differential-equations/wronskian-phase-area.svg)

## Reduction of order

If one solution $y_1$ is known, a second follows from Abel's identity. Since $W=y_1^2\,(y_2/y_1)'$, dividing by $y_1^2$ and integrating gives

$$
y_2(x)=y_1(x)\int\frac{W(x)}{y_1(x)^2}\,\dd x=y_1(x)\int\frac{\exp(-\int p\,\dd x)}{y_1(x)^2}\,\dd x
$$

This is how logarithmic second solutions arise in the *[Frobenius method](frobenius-method.md)*. The Wronskian also sits in the denominator of the variation-of-parameters formula for particular solutions, and of the Green's function of a boundary value problem, which is why it must not vanish.

**Example 1.** For $y_1=\cos\omega x$ and $y_2=\sin\omega x$, $W=\cos\omega x\cdot\omega\cos\omega x+\sin\omega x\cdot\omega\sin\omega x=\omega$. It is non-zero (and constant, as expected since $p=0$), so the two are independent.

**Example 2.** The equation $x^2y''-2xy'+2y=0$ for $x>0$ has the solution $y_1=x$ (check: $0-2x+2x=0$). In standard form $p=-2/x$, so $W=C\exp(\int2/x\,\dd x)=Cx^2$. Taking $C=1$, $y_2=x\int x^2/x^2\,\dd x=x\cdot x=x^2$. Check: $x^2\cdot2-2x\cdot2x+2x^2=0$. The Wronskian of $x$ and $x^2$ is $x\cdot2x-x^2\cdot1=x^2$, as predicted.

**Example 3: Bessel functions.** Bessel's equation of order zero, $y''+y'/x+y=0$, has $p=1/x$, so Abel's identity gives $W=C/x$ for any pair of solutions. For the standard pair $J_0$ and $Y_0$ of *[Bessel functions](../special-functions/bessel-functions.md)* the constant is $C=2/\pi$. At $x=2$, using the tabulated values $J_0(2)=0.22389$, $J_0'(2)=-J_1(2)=-0.57672$, $Y_0(2)=0.51038$ and $Y_0'(2)=-Y_1(2)=0.10703$, the determinant is $0.22389\cdot0.10703+0.51038\cdot0.57672=0.31831$, equal to $2/(2\pi)=0.31831$. The check works at any $x$: $W$ is known exactly even though $J_0$ and $Y_0$ have no elementary form.

## Common mistakes

- **Reading $W\equiv0$ as dependence for arbitrary functions.** The dichotomy needs both functions to solve the same linear ODE with continuous coefficients. Peano's example $y_1=x^2$, $y_2=x|x|$ has $W\equiv0$ on the whole real line, yet the two are not proportional on any interval containing $0$ ($y_2=y_1$ for $x>0$ and $y_2=-y_1$ for $x<0$). They cannot both solve such an equation near $x=0$. The other direction is always safe: if $W\neq0$ at even one point, the functions are independent.
- **Forgetting the standard form.** Abel's identity uses $p$ from $y''+py'+qy=0$. For $x^2y''-2xy'+2y=0$ the coefficient is $p=-2/x$, not $-2x$; divide by the leading coefficient first.
- **Ignoring singular points.** Where the leading coefficient vanishes, $p$ is not continuous and $W$ may vanish or blow up there: $W(x,x^2)=x^2$ is zero at $x=0$, the singular point of Example 2. The theorem only holds on intervals free of such points.

## Connections

The Wronskian builds on the solution structure of [second-order linear ODEs](second-order-linear-odes.md) and generalises to the determinant of a fundamental matrix of [linear systems of ODEs](linear-systems-of-odes.md). It supplies the second solution in the *[Frobenius method](frobenius-method.md)*; the boundary term $p\,(uv'-vu')$ in *[Sturm-Liouville problems](sturm-liouville-problems.md)* is $p$ times a Wronskian, constant for two solutions of the same equation by Abel's identity. In quantum mechanics a constant Wronskian of two scattering solutions expresses conservation of probability current.
