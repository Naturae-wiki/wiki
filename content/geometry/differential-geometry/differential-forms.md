---
id: geometry/differential-geometry/differential-forms
title: Differential forms
summary: Antisymmetric covariant tensor fields integrated over submanifolds, with the exterior derivative.
prerequisites: [geometry/differential-geometry/vector-fields-on-manifolds, algebra/linear-algebra/dual-spaces]
tags: [differential-forms, exterior-derivative, stokes-theorem]
aliases: [forme differenziali]
references:
  - title: "Differential form"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Differential_form"
    license: "CC-BY-SA-4.0"
    note: "k-forms integrated over oriented k-manifolds; exterior derivative with d squared = 0; the general Stokes theorem."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
What can be integrated along a curve? Not a function: the answer would depend on how fast the curve is travelled. The integrand must take each small step of the curve and turn it into a number, so that a step twice as long counts double. For a surface it must do the same with small parallelograms, and change sign when the surface is turned over. **Differential forms** are these machines. A $1$-form eats one vector, a $2$-form eats two, and none of them needs a notion of length or angle. That is why they suit a general [manifold](manifolds.md), and why the laws of electromagnetism and mechanics look simplest when written with them.

## One-forms: counting lines crossed

At each point of a manifold with coordinates $x^\mu$, a **$1$-form** $\omega$ takes a [tangent vector](vector-fields-on-manifolds.md) $V=V^\mu\partial_\mu$ and returns a number, linearly. It is an element of the [dual space](../../algebra/linear-algebra/dual-spaces.md) of the tangent space. The basic $1$-forms $\dd x^\mu$ read off components, $\dd x^\mu(V)=V^\mu$, so

$$
\omega=\omega_\mu\,\dd x^\mu,\qquad \omega(V)=\omega_\mu V^\mu .
$$

The differential of a function, $\dd f=\partial_\mu f\,\dd x^\mu$, is the first example: $\dd f(V)=V^\mu\partial_\mu f$ is the rate of change of $f$ along $V$.

There is a good picture. Draw the lines on which a function takes whole-number values. Then $\dd f(V)$ counts the lines that the arrow $V$ crosses, with a sign for the direction (exactly if the function is linear, otherwise for lines drawn finely enough and short arrows). In panel (a) of the figure $\alpha=\dd x+2\,\dd y$ is the differential of $x+2y$, and the arrow $(3,1)$ crosses $3+2\cdot1=5$ lines. Stretching the plane distorts arrows and lines together, and the count stays the same.

This makes the line integral natural. Along a curve $x^\mu(t)$ with tangent $\dot x^\mu$,

$$
\int_\gamma\omega=\int\omega_\mu\,\frac{\dd x^\mu}{\dd t}\,\dd t .
$$

Travel twice as fast, and $\dot x^\mu$ doubles while $\dd t$ halves. The result depends on the curve and its direction, not on the speed, which is what the introduction asked for. The units follow the same logic. If $\omega_\mu$ is a force in newtons and $x^\mu$ a length in metres, the integral is a work in joules.

![(a) A 1-form as a family of lines: $\alpha=\mathrm dx+2\,\mathrm dy$ applied to $V=(3,1)$ gives $5$, the number of level lines of $x+2y$ (dashed) that the arrow crosses. (b) The 2-form $\mathrm dx\wedge\mathrm dy$ applied to $V$ and $W=(1,2)$ gives the signed area of their parallelogram, positive when the turn from $V$ to $W$ is counterclockwise.](../../../figures/geometry/differential-geometry/forms-as-counters.svg)

## The wedge product and signed areas

Two $1$-forms combine into a **$2$-form** by the **wedge product**

$$
(\alpha\wedge\beta)(V,W)=\alpha(V)\,\beta(W)-\alpha(W)\,\beta(V).
$$

Exchanging $V$ and $W$ changes the sign, and so does exchanging $\alpha$ and $\beta$. In particular $\dd x\wedge\dd x=0$. In the plane, $(\dd x\wedge\dd y)(V,W)=V^xW^y-W^xV^y$ is the signed area of the parallelogram built on $V$ and $W$. For $V=(3,1)$ and $W=(1,2)$ it is $3\cdot2-1\cdot1=5$, as in panel (b).

The antisymmetry carries the Jacobian of a change of variables automatically. In polar coordinates $\dd x=\cos\varphi\,\dd r-r\sin\varphi\,\dd\varphi$ and $\dd y=\sin\varphi\,\dd r+r\cos\varphi\,\dd\varphi$. Multiplying out, with $\dd r\wedge\dd r=\dd\varphi\wedge\dd\varphi=0$,

$$
\dd x\wedge\dd y=r\cos^2\varphi\,\dd r\wedge\dd\varphi-r\sin^2\varphi\,\dd\varphi\wedge\dd r=r\,\dd r\wedge\dd\varphi .
$$

A general **$p$-form** takes $p$ vectors and changes sign when any two are exchanged:

$$
\omega=\frac1{p!}\,\omega_{\mu_1\dots\mu_p}\,\dd x^{\mu_1}\wedge\dots\wedge\dd x^{\mu_p},
$$

with components antisymmetric in all indices. The factor $1/p!$ compensates for counting each set of indices $p!$ times in the sum. In $n$ dimensions there are $\binom np$ independent components, so none survive for $p>n$. For a $p$-form $\alpha$ and a $q$-form $\beta$, $\alpha\wedge\beta=(-1)^{pq}\,\beta\wedge\alpha$.

## The exterior derivative

The **exterior derivative** $\dd$ turns a $p$-form into a $(p+1)$-form by differentiating its components and wedging:

$$
\dd\omega=\frac1{p!}\,\partial_\nu\omega_{\mu_1\dots\mu_p}\,\dd x^\nu\wedge\dd x^{\mu_1}\wedge\dots\wedge\dd x^{\mu_p}.
$$

For a $1$-form in the plane, $\omega=P\,\dd x+Q\,\dd y$, this gives $\dd\omega=(\partial_xQ-\partial_yP)\,\dd x\wedge\dd y$, the two-dimensional curl.

Applying $\dd$ twice always gives zero. The result contains $\partial_\lambda\partial_\nu\omega_{\dots}\,\dd x^\lambda\wedge\dd x^\nu$. The derivatives are symmetric under $\lambda\leftrightarrow\nu$ and the wedge is antisymmetric, so the terms cancel in pairs: $\dd^2=0$.

In $\mathbb R^3$ with Cartesian coordinates the familiar operators are one operator acting on different degrees:

| Degree | Form | Its $\dd$ contains |
|---|---|---|
| $0$ | $f$ | the [gradient](../vector-and-tensor-calculus/gradient.md) of $f$ |
| $1$ | $A_x\dd x+A_y\dd y+A_z\dd z$ | the [curl](../vector-and-tensor-calculus/curl.md) of $\vec A$ |
| $2$ | $B_x\dd y\wedge\dd z+B_y\dd z\wedge\dd x+B_z\dd x\wedge\dd y$ | the [divergence](../vector-and-tensor-calculus/divergence.md) of $\vec B$ |

Then $\dd^2=0$ contains both $\nabla\times\nabla f=0$ and $\nabla\cdot(\nabla\times\vec A)=0$.

## Stokes' theorem, with a worked example

Let $D$ be a compact oriented region of dimension $p+1$ with boundary $\partial D$, oriented to match, and let $\omega$ be a smooth $p$-form on $D$. Then

$$
\int_D\dd\omega=\int_{\partial D}\omega .
$$

For $p=0$ on an interval this is the fundamental theorem of calculus. It also contains [Green's theorem](../vector-and-tensor-calculus/greens-theorem.md), the [divergence theorem](../vector-and-tensor-calculus/divergence-theorem.md) and the classical [Stokes theorem](../vector-and-tensor-calculus/stokes-theorem.md).

**Example.** Take $\omega=x\,\dd y-y\,\dd x$ and let $D$ be the inside of an ellipse with semi-axes $3\unit{m}$ and $2\unit{m}$. Then $\dd\omega=\dd x\wedge\dd y-\dd y\wedge\dd x=2\,\dd x\wedge\dd y$, and the left side is twice the area, $2\pi\cdot3\cdot2=37.70\unit{m^2}$. On the boundary, in metres, $x=3\cos t$ and $y=2\sin t$, so

$$
\omega=3\cos t\cdot2\cos t\,\dd t+2\sin t\cdot3\sin t\,\dd t=6\,\dd t,\qquad \oint\omega=\int_0^{2\pi}6\,\dd t=12\pi=37.70 .
$$

The two sides agree. This is how the area of a region can be measured by tracing only its outline.

## Closed, exact, and holes

A form with $\dd\omega=0$ is **closed**; one that can be written $\omega=\dd\eta$ is **exact**. Every exact form is closed, since $\dd^2=0$. On a region that can be contracted to a point the converse holds too (the *Poincaré lemma*).

With a hole it can fail. On the plane without the origin let

$$
\eta=\frac{x\,\dd y-y\,\dd x}{x^2+y^2}.
$$

With $r^2=x^2+y^2$ its derivative has the coefficient $\partial_x(x/r^2)+\partial_y(y/r^2)=\frac2{r^2}-\frac{2(x^2+y^2)}{r^4}=0$, so $\eta$ is closed. Yet around the unit circle $\oint\eta=2\pi$. If $\eta$ were $\dd f$, the integral around a closed curve would be zero. Locally $\eta$ is $\dd\varphi$, but the angle $\varphi$ is not a single-valued function around the hole. Counting such forms is a way to count holes, taken up in [topology for physicists](topology-for-physicists.md).

## Common mistakes

- **Taking $\dd x\wedge\dd y$ for the $\dd x\,\dd y$ of a double integral.** The first has a sign, given by the orientation. A surface that cannot be oriented, like a Möbius strip, has no integral of $2$-forms in this sense.
- **Identifying forms and vectors.** Turning $\omega_\mu$ into a vector takes a metric, and so does the *Hodge star*, which turns $p$-forms into $(n-p)$-forms.
- **"Closed means exact."** Only when the region has no holes of the relevant kind.
- **Differentiating other tensors with $\dd$.** The trick depends on antisymmetry. Other tensors need a [connection](connections-and-covariant-derivative.md).

## Connections

In electromagnetism the potential is a $1$-form $A$ and the field a $2$-form $F=\dd A$. Then $\dd F=0$ holds automatically, and it contains two of Maxwell's equations: $\nabla\cdot\vec B=0$ and Faraday's law. The other two involve the charges and the Hodge star, hence the metric. In mechanics the [symplectic form](../../mechanics/hamiltonian-mechanics/symplectic-structure.md) $\dd q\wedge\dd p$ is a closed $2$-form that the motion preserves. The [Lie derivative](lie-derivative.md) of a form has a compact expression through $\dd$, and [gauge connections](fiber-bundles-and-gauge-connections.md) are $1$-forms with matrix values.
