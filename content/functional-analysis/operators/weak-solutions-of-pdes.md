---
id: functional-analysis/operators/weak-solutions-of-pdes
title: "Weak solutions of partial differential equations"
summary: "Turning a boundary problem into an equation tested against functions, and existence with Lax-Milgram."
prerequisites: [functional-analysis/operators/sobolev-spaces, functional-analysis/operators/riesz-representation-theorem, differential-equations/partial-differential-equations/laplace-and-poisson-equations]
tags: [partial-differential-equations, sobolev-spaces, lax-milgram]
aliases: ["soluzioni deboli", "formulazione debole", "teorema di Lax-Milgram"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/linalg/inner-form.tex, section Hilbert spaces: definition and completeness only. Weak formulation and Lax-Milgram are not covered there"
  - title: "Weak formulation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Weak_formulation"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: Lax-Milgram for a bounded coercive bilinear form on a real Hilbert space, with existence and uniqueness, and its use for the Poisson problem. Constants not compared."
---

A loaded string hangs in some shape even when the load jumps abruptly from one value to another. At the jump the second derivative of the shape does not exist, so the differential equation fails there, although the physical problem is perfectly sensible. The remedy is to stop asking for the equation at every point. Multiply it by a smooth test function, integrate, and move one derivative onto the test function. The resulting family of equations needs only one derivative of the unknown. A function that satisfies all of them is called a weak solution, and in a Hilbert space such functions can be found by a short geometric argument.

## From the equation to its weak form

Let $\Omega\subset\mathbb{R}^n$ be a bounded open set and let $f\in L^2(\Omega)$ be real. Consider the [Poisson problem](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md)
$$
-\Delta u=f\ \text{ in }\Omega,\qquad u=0\ \text{ on }\partial\Omega .
$$
Suppose first that $u$ is twice continuously differentiable in $\Omega$, and let $v$ be a smooth function with compact support in $\Omega$. Multiply by $v$ and integrate by parts. The boundary term vanishes because $v$ is zero near the boundary, so
$$
\int_\Omega \nabla u\cdot\nabla v\,\dd x=\int_\Omega f\,v\,\dd x .
$$

The natural space for this identity is the [Sobolev space](sobolev-spaces.md) $H^1_0(\Omega)$. It is the closure, in the norm $\|v\|_{H^1}^2=\|v\|_{L^2}^2+\|\nabla v\|_{L^2}^2$, of the smooth functions with compact support in $\Omega$. Its elements have weak first derivatives in $L^2$, and membership replaces the condition of vanishing on the boundary.

**Definition.** A function $u\in H^1_0(\Omega)$ is a *weak solution* of the Poisson problem if the identity above holds for every $v\in H^1_0(\Omega)$.

It is enough to test with smooth compactly supported $v$: both sides are continuous in $v$ for the $H^1$ norm, and these functions are dense by definition.

Nothing is lost for regular functions. If a weak solution $u$ happens to be twice continuously differentiable and $f$ is continuous, integrating by parts backwards gives $\int_\Omega(-\Delta u-f)v\,\dd x=0$ for every test function. If $-\Delta u-f$ were positive at some point, it would be positive on a small ball, and a nonnegative test function supported there, not identically zero, would give a positive integral. The negative case is the same, so the equation holds at every point.

## The Lax-Milgram theorem

**Theorem.** Let $H$ be a real Hilbert space and let $B:H\times H\to\mathbb{R}$ be bilinear. Assume there are constants $M,\alpha>0$ with
$$
|B(u,v)|\le M\|u\|\,\|v\|,\qquad B(u,u)\ge\alpha\|u\|^2
$$
for all $u,v\in H$. Let $F:H\to\mathbb{R}$ be a bounded linear functional. Then there is exactly one $u\in H$ with $B(u,v)=F(v)$ for all $v\in H$, and $\|u\|\le\|F\|/\alpha$.

The second assumption is called *coercivity*. The form $B$ need not be symmetric.

*Proof.* If $H=\{0\}$ there is nothing to prove, so let $H\ne\{0\}$; the two assumptions then give $\alpha\le M$. Fix $u$. The map $v\mapsto B(u,v)$ is a bounded linear functional, so the [Riesz representation theorem](riesz-representation-theorem.md) gives a unique vector $Au$ with $B(u,v)=\langle Au,v\rangle$ for all $v$. Uniqueness and the linearity of $B$ in $u$ make $A$ linear. Taking $v=Au$ gives $\|Au\|^2\le M\|u\|\,\|Au\|$, hence $\|Au\|\le M\|u\|$. Riesz also gives $\varphi\in H$ with $F(v)=\langle\varphi,v\rangle$. The problem has become $Au=\varphi$.

For $\rho>0$ put $T(u)=u-\rho(Au-\varphi)$. A fixed point of $T$ is the same thing as a solution. For $u_1,u_2\in H$ let $w=u_1-u_2$. Then
$$
\|T(u_1)-T(u_2)\|^2=\|w-\rho Aw\|^2=\|w\|^2-2\rho B(w,w)+\rho^2\|Aw\|^2\le(1-2\rho\alpha+\rho^2M^2)\|w\|^2 .
$$
Choose $\rho=\alpha/M^2$. The factor becomes $1-\alpha^2/M^2$, which lies in $[0,1)$ because $\alpha\le M$. So $T$ is a contraction of a complete space, and the [contraction mapping theorem](../../real-analysis/metric-spaces/contraction-mapping-theorem.md) gives exactly one fixed point. Finally,
$$
\alpha\|u\|^2\le B(u,u)=F(u)\le\|F\|\,\|u\|,
$$
and dividing by $\|u\|$, when it is not zero, proves the bound. $\blacksquare$

## Existence for the Poisson problem

Take $B(u,v)=\int_\Omega\nabla u\cdot\nabla v\,\dd x$ and $F(v)=\int_\Omega fv\,\dd x$ on $H^1_0(\Omega)$. The Cauchy-Schwarz inequality shows that $B$ is bounded with $M=1$ and that $F$ is bounded with $\|F\|\le\|f\|_{L^2}$. Coercivity needs one more inequality.

**Poincaré inequality.** If $\Omega$ lies in the strip $0<x_1<L$, then $\|v\|_{L^2}\le L\|\nabla v\|_{L^2}$ for all $v\in H^1_0(\Omega)$.

*Proof.* Let $v$ be smooth with compact support in $\Omega$, extended by zero. Write $x=(x_1,x')$. Since $v(0,x')=0$, Cauchy-Schwarz gives
$$
|v(x_1,x')|^2=\Bigl|\int_0^{x_1}\partial_1v(t,x')\,\dd t\Bigr|^2\le L\int_0^L|\partial_1v(t,x')|^2\,\dd t .
$$
Integrate over $x_1\in(0,L)$ and then over $x'$ to get $\|v\|^2\le L^2\|\partial_1v\|^2\le L^2\|\nabla v\|^2$. Density extends the result to $H^1_0(\Omega)$. $\blacksquare$

A bounded set fits in such a strip after a translation. Therefore $\|v\|_{H^1}^2\le(1+L^2)\|\nabla v\|_{L^2}^2$, which is coercivity with $\alpha=1/(1+L^2)$. Lax-Milgram now says that for every $f\in L^2(\Omega)$ the Poisson problem has exactly one weak solution. No smoothness of the boundary was used.

## A string with a jump in the load

Let $\Omega=(0,1)$, with $f=1$ on $(0,\tfrac12)$ and $f=0$ on $(\tfrac12,1)$. Look for a function that is a parabola on the left and a line on the right, zero at both ends:
$$
u(x)=ax-\tfrac12x^2\ \ (x\le\tfrac12),\qquad u(x)=b(1-x)\ \ (x\ge\tfrac12).
$$
Continuity of $u$ at $\tfrac12$ gives $a-\tfrac14=b$, and continuity of $u'$ gives $a-\tfrac12=-b$. Hence $a=\tfrac38$ and $b=\tfrac18$. Integrating by parts on each half, the terms at $\tfrac12$ cancel because $u'$ is continuous, and what remains is $\int_0^1u'v'\,\dd x=\int_0^{1/2}v\,\dd x$. So $u$ is the weak solution, although $u''$ jumps from $-1$ to $0$ at the midpoint and no twice differentiable solution exists.

As a check take $v=u$. The left side is $\int_0^{1/2}(\tfrac38-x)^2\dd x+\tfrac12\cdot\tfrac1{64}=\tfrac{7}{384}+\tfrac{3}{384}=\tfrac{5}{192}$. The right side is $\int_0^{1/2}(\tfrac38x-\tfrac12x^2)\,\dd x=\tfrac3{64}-\tfrac1{48}=\tfrac5{192}$. They agree.

![Weak solution $u$ of the string problem (blue), with load $1$ on the left half and $0$ on the right half. The red dots and dashed line are the approximation by three hat functions; here it is exact at the nodes.](../../../figures/functional-analysis/operators/weak-solution-string.svg)

The weak form is also a recipe for computation. Replace $H^1_0$ by the span of three piecewise linear hat functions centred at $\tfrac14,\tfrac12,\tfrac34$, and test only with those. The nodal values $c_1,c_2,c_3$ satisfy
$$
4(2c_1-c_2)=\tfrac14,\qquad 4(-c_1+2c_2-c_3)=\tfrac18,\qquad 4(-c_2+2c_3)=0,
$$
with solution $\tfrac1{16},\tfrac1{16},\tfrac1{32}$. These equal $u(\tfrac14),u(\tfrac12),u(\tfrac34)$. Exactness at the nodes is special to this one-dimensional problem; the method itself, the *finite element method*, works in any dimension.

## Common mistakes and where it leads

- **Forgetting coercivity.** On $(0,1)$ consider $-u''-\pi^2u=f$ with zero boundary values. The form $B(u,v)=\int_0^1(u'v'-\pi^2uv)\,\dd x$ is bounded, but $B(s,v)=0$ for all $v\in H^1_0$ when $s(x)=\sin\pi x$. Uniqueness fails, since multiples of $s$ can be added. Existence fails too: for $f=s$, testing with $v=s$ would give $0=\int_0^1s^2\,\dd x=\tfrac12$.
- **Testing with too few functions.** One test function gives one number, not an equation. The identity must hold for a dense set of them.
- **Dropping the function space.** On $(0,1)$ the function $u+1$ satisfies the same integral identity as $u$ for every $v\in H^1_0$. Only the requirement $u\in H^1_0$ records the boundary condition.
- **Assuming smoothness.** Lax-Milgram gives one weak derivative. Showing that better data give a better solution is a separate subject, *elliptic regularity*, which is not proved here.

When $B$ is symmetric, the weak solution is also the unique minimiser of $\tfrac12B(v,v)-F(v)$, which connects this page with the calculus of variations. For time-dependent problems the same operators generate [semigroups](semigroups-of-operators.md).
