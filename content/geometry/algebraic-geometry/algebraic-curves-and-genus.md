---
id: geometry/algebraic-geometry/algebraic-curves-and-genus
title: "Algebraic curves and genus"
summary: "Plane curves, their singular points, and the number that links their algebra to the topology of a surface."
prerequisites: [geometry/algebraic-geometry/bezouts-theorem, topology/algebraic-topology/classification-of-surfaces]
tags: [algebraic-geometry, plane-curves, genus]
aliases: [Curve algebriche, Genere di una curva, Formula genere-grado]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Genus–degree formula"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Genus%E2%80%93degree_formula"
    license: "CC-BY-SA-4.0"
    note: "Read as extracted text without its formulas: degree determines genus, cubic 1 and quartic 3, ordinary singular points lower the genus."
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Files affine-projective, complex-structure and morphism (.tex) in tex/riemann-surface: smooth plane curves as compact Riemann surfaces, genus, the cubic of genus 1, local form of a map."
---

An equation in two complex unknowns has a set of solutions with two real dimensions: a surface, although algebra calls it a curve. If the curve is smooth and its points at infinity are included, the surface is closed, and closed connected orientable surfaces are classified by one number, how many handles they have. That number, the genus, can be computed from the degree of the equation alone.

## Smooth and singular points

Let $F\in\mathbb C[x,y,z]$ be homogeneous of degree $d\ge1$ without repeated factors, and let $C\subset\mathbb P^2$ be the curve $F=0$. A point of $C$ is **singular** if the three partial derivatives $F_x,F_y,F_z$ vanish there, and **smooth** otherwise. A curve without singular points is called smooth.

Differentiating $F(\lambda x,\lambda y,\lambda z)=\lambda^dF(x,y,z)$ with respect to $\lambda$ at $\lambda=1$ gives **Euler's relation**
$$
xF_x+yF_y+zF_z=d\,F .
$$
So a point where all three derivatives vanish is automatically on $C$. In the chart $z=1$, with $f(x,y)=F(x,y,1)$, a point of the curve is singular exactly when $f_x=f_y=0$ there, because $F=F_x=F_y=0$ and $z=1$ force $F_z=0$.

Three cubics show what can happen at the origin.

- $y^2=x^3-x$: here $f_x=-3x^2+1$ and $f_y=2y$. The equations $y=0$, $x^3=x$ and $3x^2=1$ have no common solution. The point at infinity $(0:1:0)$ is smooth too, since $F=y^2z-x^3+xz^2$ has $F_z=1$ there. The curve is smooth.
- $y^2=x^3+x^2$: the origin is singular. The lowest-degree part of the equation, $y^2-x^2=(y-x)(y+x)$, gives two tangent directions. This is a **node**.
- $y^2=x^3$: the origin is singular with one double tangent direction, $y^2=0$. This is a **cusp**.

![Real points of three cubics: the smooth curve $y^2=x^3-x$, the node $y^2=x^3+x^2$ and the cusp $y^2=x^3$. The complex points of the first form a torus, although its real points are in two pieces](../../../figures/geometry/algebraic-geometry/three-cubics.svg)

**A smooth plane curve is irreducible.** If $F=GH$ with both degrees positive, then by [Bézout's theorem](bezouts-theorem.md) $G$ and $H$ have a common zero $P$ (also if they have a common factor). The product rule $F_x=G_xH+GH_x$, and the same for $y$ and $z$, shows that all derivatives of $F$ vanish at $P$, so $P$ is singular.

## From a curve to a surface

Near a smooth point one of the derivatives, say $f_y$, is not zero. The implicit function theorem for holomorphic functions then gives $y$ as a holomorphic function of $x$, so a neighbourhood of the point looks like a disc in $\mathbb C$. Hence a smooth curve $C$ is a surface in the topological sense. It is compact, being closed in the compact space $\mathbb P^2$. It is orientable, because holomorphic changes of coordinate preserve orientation. It is also connected, a theorem on irreducible curves that we quote.

By the [classification of surfaces](../../topology/algebraic-topology/classification-of-surfaces.md), $C$ is a sphere with $g\ge0$ handles. The number $g$ is the **genus** of $C$, and the [Euler characteristic](../../topology/algebraic-topology/simplicial-complexes-and-euler-characteristic.md) is
$$
\chi(C)=2-2g .
$$

## The genus–degree formula

**Theorem.** A smooth curve of degree $d$ in $\mathbb P^2$ has genus
$$
g=\frac{(d-1)(d-2)}2 .
$$

*Proof.* We compare $C$ with a sphere by projecting it, and count the points where sheets come together.

*The projection.* Choose coordinates so that $(0:1:0)$ is not on $C$. Then $y^d$ has a nonzero coefficient in $F$. Let $\pi\colon C\to\mathbb P^1$ be $\pi(x:y:z)=(x:z)$; it is defined on all of $C$, since $x=z=0$ would give the excluded point. Over a fixed $(x:z)$ the equation $F=0$ has degree $d$ in $y$, so there are $d$ preimages, counted with multiplicity.

*Ramification.* Let $e_P\ge1$ be the multiplicity of $P\in C$ in its fibre, so that the values $e_P$ in each fibre add up to $d$. We show that in suitable local coordinates $\pi$ is $u\mapsto u^{e_P}$. Work in the chart $z=1$, with $P=(0,0)$; the points with $z=0$ are treated in the chart $x=1$. Then $e_P$ is the order of the zero of $f(0,y)$ at $y=0$.

- If $f_y(P)\neq0$, this zero is simple, so $e_P=1$, and $u=x$ is a local coordinate on $C$.
- If $f_y(P)=0$, then $f_x(P)\ne0$ by smoothness, so $y$ is a local coordinate and $C$ is $x=\varphi(y)$ near $P$. There $f(x,y)=(x-\varphi(y))\,k(x,y)$ with $k$ holomorphic and $k(P)\ne0$. Putting $x=0$ shows that $\varphi$ vanishes at $0$ to order $e=e_P$. So $\varphi(y)=y^{e}h(y)$ with $h(0)\neq0$. Near $0$ the function $h$ has a holomorphic $e$-th root $r$, and $u=y\,r(y)$ is a local coordinate, since its derivative at $0$ is $r(0)\ne0$. In it $x=u^{e}$.

*Claim: $e_P-1=I_P(F,F_y)$.* If $f_y(P)\neq0$, then $P$ is not on the curve $F_y=0$, and both sides are $0$. In the second case, differentiating $f(\varphi(y),y)=0$,
$$
f_y=-f_x\,\varphi'(y)\quad\text{along } C .
$$
As $f_x\neq0$ near $P$, $f_y$ vanishes along $C$ to the order of $\varphi'$, which is $e_P-1$. At a smooth point of $C$, the order of vanishing along $C$ is the intersection multiplicity (quoted).

*Counting with Bézout.* Let $d\ge2$. The polynomial $F_y$ is not zero and has degree $d-1$. As $F$ is irreducible, it has no common factor with $F_y$. So
$$
\sum_P(e_P-1)=d(d-1).
$$
*Euler characteristics.* Triangulate the sphere $\mathbb P^1$ with the finitely many images of points with $e_P>1$ among the vertices. Away from these images $\pi$ is a [covering](../../topology/algebraic-topology/covering-spaces.md) with $d$ sheets. An edge or a triangle without its vertices is simply connected, so it lifts to $d$ disjoint copies. We quote the standard fact that these lifts, with the preimages of the vertices, cut $C$ into triangles that can be used to compute $\chi(C)$.

Say the triangulation of $\mathbb P^1$ has $v$ vertices, $k$ edges and $t$ triangles, with $v-k+t=2$. Upstairs there are $dk$ edges and $dt$ triangles, but a vertex $Q$ has only $d-\sum_{\pi(P)=Q}(e_P-1)$ preimages. Therefore
$$
\chi(C)=2d-\sum_P(e_P-1)=2d-d(d-1)=3d-d^2 .
$$
From $2-2g=3d-d^2$ we get $2g=d^2-3d+2=(d-1)(d-2)$. For $d=1$ the projection is a bijection from a line to $\mathbb P^1$, and $g=0$. $\blacksquare$

| Degree | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Genus | 0 | 0 | 1 | 3 | 6 | 10 |

The identity between Euler characteristics used in the proof is a case of the **Riemann–Hurwitz formula**.

## Worked example: the Fermat quartic

Let $C$ be $x^4+y^4=z^4$. The derivatives $4x^3$, $4y^3$, $-4z^3$ vanish together only at $x=y=z=0$, which is not a point of $\mathbb P^2$, so $C$ is smooth. The formula predicts $g=\tfrac12\cdot3\cdot2=3$.

We check by hand. The point $(0:1:0)$ is not on $C$. Over $(x:z)$ the preimages are the solutions of $y^4=z^4-x^4$: four of them, except where $x^4=z^4$. That happens at four points of $\mathbb P^1$, namely $x/z=1,\uI,-1,-\uI$, where $y=0$ is the sole preimage and $e_P=4$. So $\sum(e_P-1)=4\cdot3=12=d(d-1)$, and
$$
\chi(C)=4\cdot2-12=-4=2-2\cdot3 .
$$
A second check uses the cubic $y^2=x^3-x$ and the map $(x,y)\mapsto x$, extended to infinity. It has two sheets. They come together over $x=0,1,-1$, where $y=0$, and over $x=\infty$, where $C$ has one point. So $\chi=2\cdot2-4=0$ and $g=1$: a torus.

## What singular points do

The theorem needs smoothness. Lines of slope $t$ through the node of $y^2=x^3+x^2$ give $t^2x^2=x^3+x^2$, hence
$$
x=t^2-1,\qquad y=t(t^2-1).
$$
For $t=2$ this is $(3,6)$, and $36=27+9$. The curve is covered by a sphere of parameters $t$, with $t=1$ and $t=-1$ both going to the node. The cusp has the parametrisation $(t^2,t^3)$. So both singular cubics come from a surface of genus $0$, not $1$.

In general an irreducible curve is the image of a smooth compact surface, one-to-one apart from finitely many points, and the genus of that surface is called its **geometric genus**. If the only singular points are nodes, each of them lowers it by $1$ with respect to $(d-1)(d-2)/2$. We quote both facts without proof; the nodal cubic agrees with the second: $1-1=0$.

## Common mistakes and where it leads

- **Reading the genus from the real picture.** The real points of $y^2=x^3-x$ form two separate pieces, while the complex curve is one connected torus.
- **Forgetting infinity.** The affine quartic $y=x^4$ has no singular point in $\mathbb C^2$, but $yz^3=x^4$ is singular at $(0:1:0)$, and the formula does not apply. Its geometric genus is $0$, since $x$ parametrises it.
- **Expecting every genus.** A smooth plane curve never has genus $2$: the formula gives at most $1$ for $d\le3$ and at least $3$ for $d\ge4$. Yet genus $2$ occurs. Glue the smooth affine curves $y^2=x^6-1$ and $w^2=1-s^6$ by $s=1/x$, $w=y/x^3$. The result is a compact surface with two sheets over the sphere of $x$, which come together just over the six points $x^6=1$. There the sheets join, so it is connected, and the count of the proof gives $\chi=2\cdot2-6=-2$, that is $g=2$.

Smooth cubics with a chosen point are the [elliptic curves](../../number-theory/algebraic-number-theory/elliptic-curves.md), whose torus carries a group law. By the [Gauss–Bonnet theorem](../curves-and-surfaces/gauss-bonnet-theorem.md) the genus determines the total curvature of a closed orientable surface, and *Riemann surfaces* study the same objects by complex analysis.
