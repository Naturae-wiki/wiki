---
id: calculus/multivariable-calculus/line-integrals
title: "Line integrals"
summary: "Integrating a function or a vector field along a curve, and fields whose integral does not depend on the path."
prerequisites: [calculus/integrals/integration-by-substitution, calculus/multivariable-calculus/partial-derivatives, geometry/vector-algebra/dot-product]
tags: [line-integrals, conservative-fields, potential]
aliases: [integrali curvilinei, integrali di linea, campi conservativi]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Volume II, ch-one-dim-ints-sv.tex: path integrals, reparametrization, path independence, Poincaré lemma."
---
An ordinary integral adds up contributions along a straight interval. A line integral does the same along a curve. There are two versions. If a wire has a known density at each point, adding density times length gives its mass: this is the integral of a *function* along the curve. If a force acts on a bead that slides along the wire, adding the part of the force along the direction of motion gives the work: this is the integral of a *vector field*.

The second version hides a good question. Going from one point to another by two different roads, do you get the same total? For some fields the answer is always yes, and these are the gradients. For the others the road matters.

## The two definitions

A **smooth path** is a map $\gamma:[a,b]\to\mathbb R^n$ with continuous derivative and $\gamma'(t)\ne0$ for all $t$. A piecewise smooth path is made of finitely many smooth ones joined end to end, and its integrals are the sums over the pieces.

Let $f$ be a continuous function and $\vec F=(F_1,\dots,F_n)$ a continuous vector field, both defined on the image of $\gamma$. Define

$$
\int_\gamma f\,\dd s=\int_a^b f(\gamma(t))\,|\gamma'(t)|\,\dd t,\qquad
\int_\gamma\vec F\cdot\dd\vec r=\int_a^b\vec F(\gamma(t))\cdot\gamma'(t)\,\dd t .
$$

In time $\dd t$ the point travels a length $|\gamma'|\,\dd t$, which explains the first formula. With $f=1$ it gives the length of the curve. In the second, the [dot product](../../geometry/vector-algebra/dot-product.md) picks out the component of $\vec F$ along the motion: if $\vec T=\gamma'/|\gamma'|$ is the unit tangent, then $\int_\gamma\vec F\cdot\dd\vec r=\int_\gamma(\vec F\cdot\vec T)\,\dd s$. In coordinates one also writes $\int_\gamma F_1\,\dd x_1+\dots+F_n\,\dd x_n$.

## The parametrisation does not matter, the direction may

Let $h:[c,d]\to[a,b]$ be continuously differentiable and onto, with $h'\neq0$ everywhere, so that $\gamma\circ h$ runs along the same curve at another speed. By the chain rule $(\gamma\circ h)'(\tau)=\gamma'(h(\tau))\,h'(\tau)$.

If $h'>0$, then $h(c)=a$ and $h(d)=b$, and [substitution](../integrals/integration-by-substitution.md) $t=h(\tau)$ gives

$$
\int_c^d\vec F(\gamma(h(\tau)))\cdot\gamma'(h(\tau))\,h'(\tau)\,\dd\tau=\int_a^b\vec F(\gamma(t))\cdot\gamma'(t)\,\dd t .
$$

If $h'<0$, the endpoints are exchanged, $h(c)=b$ and $h(d)=a$, and the result changes sign. For the integral of a function the factor is $|h'|$. When $h'<0$, we have $|h'|=-h'$, and this extra minus sign cancels the one from the exchanged endpoints. So:

- $\int_\gamma f\,\dd s$ depends on the curve and how often it is covered, not on the direction;
- $\int_\gamma\vec F\cdot\dd\vec r$ changes sign when the curve is traversed backwards.

## Worked examples

**A semicircular wire.** Let $\gamma(t)=(R\cos t,R\sin t)$ with $0\le t\le\pi$, so $|\gamma'|=R$. The length is $\pi R$. If the density is $f(x,y)=y$, the integral is

$$
\int_0^\pi R\sin t\cdot R\,\dd t=2R^2 .
$$

The average height of the wire is therefore $2R^2/(\pi R)=2R/\pi\approx0.64\,R$, between $0$ and $R$ as it must be.

**Two roads, two answers.** Take $\vec F=(-y,x)$ and go from $(1,0)$ to $(0,1)$. Along the quarter circle $(\cos t,\sin t)$ the field equals $\gamma'(t)$, so the integrand is $1$ and the result is $\pi/2\approx1.571$. Along the segment $(1-t,t)$, $0\le t\le1$, we have $\gamma'=(-1,1)$ and $\vec F=(-t,1-t)$. The integrand is $t+(1-t)=1$, and the result is $1$. The difference, $\pi/2-1$, is twice the area between the two roads, as [Green's theorem](../../geometry/vector-and-tensor-calculus/greens-theorem.md) predicts for this field.

![The field $(-y,x)$ and two paths from $(1,0)$ to $(0,1)$. The integral is $\pi/2$ along the arc and $1$ along the segment.](../../../figures/calculus/multivariable-calculus/two-paths-rotating-field.svg)

## Fields that ignore the path

**Theorem.** Let $U\subset\mathbb R^n$ be open and path connected, meaning that any two points are joined by a piecewise smooth path in $U$. Let $\vec F$ be a continuous vector field on $U$. These statements are equivalent:

1. there is a $\varphi$ with continuous [partial derivatives](partial-derivatives.md) on $U$ such that $\vec F=\nabla\varphi$;
2. the integral of $\vec F$ around every closed path in $U$ is zero;
3. the integral of $\vec F$ between two points of $U$ does not depend on the path chosen in $U$.

Such a field is called **conservative**, and $\varphi$ is a **potential**.

**1 implies 2.** On a smooth path from $A$ to $B$, the chain rule and the fundamental theorem of calculus give

$$
\int_\gamma\nabla\varphi\cdot\dd\vec r=\int_a^b\frac{\dd}{\dd t}\varphi(\gamma(t))\,\dd t=\varphi(B)-\varphi(A).
$$

For a piecewise smooth path the intermediate values cancel in the sum. If the path is closed, $A=B$ and the result is zero.

**2 implies 3.** Given two paths from $A$ to $B$, follow the first and return along the second. The closed path gives zero, and the return contributes the second integral with a minus sign. So the two are equal.

**3 implies 1.** Fix $P\in U$ and let $\varphi(x)$ be the integral from $P$ to $x$ along any path. Let $e_j$ be a vector of the standard basis. For small $h\ne0$ the segment from $x$ to $x+he_j$ lies in $U$, because $U$ is open. Reach $x+he_j$ by passing through $x$ and then following the segment $x+the_j$:

$$
\frac{\varphi(x+he_j)-\varphi(x)}{h}=\int_0^1F_j(x+the_j)\,\dd t .
$$

As $h\to0$, continuity of $F_j$ makes the right-hand side tend to $F_j(x)$. So $\partial\varphi/\partial x_j=F_j$, which is continuous. $\blacksquare$

**Finding a potential.** Let $\vec F=(2xy,\;x^2+2y)$. Integrating the first component in $x$ gives $\varphi=x^2y+c(y)$. Then $\partial_y\varphi=x^2+c'(y)$ must equal $x^2+2y$, so $c=y^2$ up to a constant, and $\varphi=x^2y+y^2$. From $(0,0)$ to $(1,2)$ the integral is $2+4=6$. A direct check along $(t,2t)$: the integrand is $4t^2+2(t^2+4t)=6t^2+8t$, whose integral over $[0,1]$ is $2+4=6$.

## A test, and its limit

If $\vec F=\nabla\varphi$ has continuous derivatives, equality of mixed derivatives forces $\partial F_j/\partial x_k=\partial F_k/\partial x_j$. This is a quick way to rule a field out: for $(-y,x)$ the two are $-1$ and $1$. The converse holds on domains without holes that a loop can get caught on, for example on star-shaped ones, where some point is joined to each of the others by a segment inside the domain (the *Poincaré lemma*, not proved here).

The domain matters. On the plane without the origin, the field $\vec F=\left(-y,x\right)/(x^2+y^2)$ passes the test: both derivatives equal $(y^2-x^2)/(x^2+y^2)^2$. But around the unit circle its integral is $\int_0^{2\pi}1\,\dd t=2\pi\ne0$, so it has no potential there.

## Common mistakes and where it leads

- **Leaving out the speed.** $\dd s$ is $|\gamma'(t)|\,\dd t$, not $\dd t$.
- **Trusting one closed path.** A zero around one loop proves nothing; the theorem asks for all of them.
- **Trusting the test on any domain.** Check for holes first.

In mechanics the line integral of a force is its [work](../../mechanics/work-and-energy/work-of-a-variable-force.md), and path independence defines [conservative forces](../../mechanics/work-and-energy/conservative-forces.md), with potential energy $-\varphi$. One dimension up, the same ideas lead to [surface integrals](surface-integrals.md), and [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md) joins the two.
