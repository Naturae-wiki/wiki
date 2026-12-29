---
id: geometry/curves-and-surfaces/gauss-bonnet-theorem
title: "Gauss-Bonnet theorem"
summary: "The total curvature of a closed surface depends only on its shape up to deformation."
prerequisites: [geometry/curves-and-surfaces/geodesics-on-surfaces, topology/algebraic-topology/simplicial-complexes-and-euler-characteristic]
tags: [differential-geometry, curvature, euler-characteristic]
aliases: [teorema di Gauss-Bonnet, curvatura totale, eccesso angolare]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Gauss–Bonnet theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gauss%E2%80%93Bonnet_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement with boundary and corners, geodesic triangles, sphere octant, hemisphere, torus, and the open disc showing that compactness is needed. Formulas are derived on this page."
---

Dent a ball. Near the dent some places become more curved, others become saddle-shaped, and the curvature changes at many points. Yet when the curvature is added up over the whole surface, the total is what it was before. Gains and losses cancel exactly, for any smooth dent. To change the total you must alter the surface more drastically, for instance by giving it a handle. The Gauss-Bonnet theorem says this and computes the total by counting vertices, edges and faces.

## Statement

Let $S\subset\mathbb R^3$ be a smooth surface oriented by a unit normal $\vec n$, with [Gaussian curvature](gaussian-curvature.md) $K$ and area element $\dd A$. For a unit-speed curve $\gamma$ on $S$ the geodesic curvature is $\kappa_g=\gamma''\cdot(\vec n\times\gamma')$, as on the page about [geodesics](geodesics-on-surfaces.md).

**Local theorem.** Let $R\subset S$ be a region homeomorphic to a closed disc, contained in one coordinate patch, whose boundary is made of finitely many smooth arcs, with no cusps. Run along $\partial R$ with $R$ on the left, that is, with $\vec n\times\gamma'$ pointing into $R$. Let $\theta_1,\dots,\theta_m\in(-\pi,\pi)$ be the exterior angles at the corners, by which the direction jumps. Then

$$
\iint_RK\,\dd A+\int_{\partial R}\kappa_g\,\dd s+\sum_{i=1}^m\theta_i=2\pi .
$$

**Global theorem.** If $S$ is compact, oriented and without boundary, and $\chi(S)$ is its [Euler characteristic](../../topology/algebraic-topology/simplicial-complexes-and-euler-characteristic.md), then

$$
\iint_SK\,\dd A=2\pi\,\chi(S).
$$

For a connected surface of genus $g$, a sphere with $g$ handles, $\chi(S)=2-2g$ and the total is $4\pi(1-g)$. The two theorems have different characters. The first is a balance sheet for one patch: curvature inside, turning along the sides, turning at the corners, and one full turn in total. The second has no boundary left to record. Its left side depends on lengths and angles; its right side does not change under any [homeomorphism](../../topology/general-topology/continuous-maps-and-homeomorphisms.md).

## Proof of the local theorem

We quote one topological fact, the *theorem of turning tangents*, and prove the rest.

**Step 1: a frame.** Let $\vec x(u,v)$ be the patch, with $\vec n$ in the direction of $\vec x_u\times\vec x_v$. Put $e_1=\vec x_u/|\vec x_u|$ and $e_2=\vec n\times e_1$, so that $e_1,e_2,\vec n$ is an orthonormal frame depending smoothly on $(u,v)$. Along a smooth arc of $\partial R$ write

$$
\gamma'=\cos\phi\,e_1+\sin\phi\,e_2,\qquad \vec n\times\gamma'=-\sin\phi\,e_1+\cos\phi\,e_2 ,
$$

with $\phi$ a smooth angle.

**Step 2: geodesic curvature.** Differentiate $\gamma'$:

$$
\gamma''=\phi'\,(\vec n\times\gamma')+\cos\phi\,e_1'+\sin\phi\,e_2' .
$$

From $e_i\cdot e_i=1$ we get $e_i'\cdot e_i=0$, and from $e_1\cdot e_2=0$ we get $e_2'\cdot e_1=-e_1'\cdot e_2$. Taking the product with $\vec n\times\gamma'$,

$$
\kappa_g=\phi'+\cos^2\phi\,(e_1'\cdot e_2)-\sin^2\phi\,(e_2'\cdot e_1)=\phi'+e_1'\cdot e_2 .
$$

**Step 3: integrate around the boundary.** Since $e_1'=(e_1)_uu'+(e_1)_vv'$,

$$
\int_{\partial R}\kappa_g\,\dd s=\int_{\partial R}\phi'\,\dd s+\oint_{\partial R}P\,\dd u+Q\,\dd v,\qquad P=(e_1)_u\cdot e_2,\quad Q=(e_1)_v\cdot e_2 .
$$

The theorem of turning tangents says that the direction makes one full turn relative to $e_1$, jumps included: $\int_{\partial R}\phi'\,\dd s+\sum\theta_i=2\pi$. This is the quoted fact.

**Step 4: Green's theorem.** By [Green's theorem](../vector-and-tensor-calculus/greens-theorem.md) the last integral equals $\iint(Q_u-P_v)\,\dd u\,\dd v$ over the parameter region. The terms with $(e_1)_{uv}$ cancel, leaving

$$
Q_u-P_v=(e_1)_v\cdot(e_2)_u-(e_1)_u\cdot(e_2)_v .
$$

The derivatives of $e_1$ have no component along $e_1$, those of $e_2$ none along $e_2$. So in each product the $\vec n$ components alone contribute. As $e_i\cdot\vec n=0$, we have $(e_i)_u\cdot\vec n=-e_i\cdot\vec n_u$, and similarly for $v$. Hence

$$
Q_u-P_v=(e_1\cdot\vec n_v)(e_2\cdot\vec n_u)-(e_1\cdot\vec n_u)(e_2\cdot\vec n_v)=-(\vec n_u\times\vec n_v)\cdot\vec n .
$$

The vectors $\vec n_u,\vec n_v$ are tangent, so $(\vec n_u,\vec n_v)=(\vec x_u,\vec x_v)A$ for a $2\times2$ matrix $A$. Let $g$ and $h$ be the matrices of the first and second fundamental forms. Differentiating $\vec x_u\cdot\vec n=\vec x_v\cdot\vec n=0$ gives $gA=-h$, hence $\det A=\det h/\det g=K$, which means $\vec n_u\times\vec n_v=K\,\vec x_u\times\vec x_v$. Therefore $Q_u-P_v=-K\,|\vec x_u\times\vec x_v|$, and the integral is $-\iint_RK\,\dd A$. Substituting in Step 3 gives the statement. $\square$

## From the disc to the closed surface

We also quote that $S$ can be cut into finitely many curved triangles with smooth sides, each inside a patch, meeting along whole sides or at vertices. Let $V,E,T$ be the numbers of vertices, edges and triangles. An interior angle $\alpha$ corresponds to an exterior angle $\pi-\alpha$, so for each triangle

$$
\iint_{\text{triangle}}K\,\dd A+\int_{\text{boundary}}\kappa_g\,\dd s+3\pi-(\alpha_1+\alpha_2+\alpha_3)=2\pi .
$$

Add over all triangles. Each edge is run twice, in opposite directions, and reversing direction changes the sign of $\kappa_g$: the boundary integrals cancel. The angles around each vertex add up to $2\pi$, so all of them add up to $2\pi V$. Therefore

$$
\iint_SK\,\dd A=2\pi V-\pi T .
$$

Every triangle has three edges and every edge lies on two triangles, so $3T=2E$, that is, $T=2E-2T$. This gives $2\pi V-\pi(2E-2T)=2\pi(V-E+T)=2\pi\chi(S)$. $\square$

## Worked examples

**Geodesic triangles.** If the sides are geodesics, $\kappa_g=0$ and the local theorem becomes

$$
\alpha_1+\alpha_2+\alpha_3=\pi+\iint_RK\,\dd A .
$$

In the plane the sum is $\pi$. On a unit sphere it exceeds $\pi$ by the area. An octant has three right angles: the excess is $3\pi/2-\pi=\pi/2$, and indeed the area is $4\pi/8=\pi/2$. Where $K<0$, as in [hyperbolic geometry](../euclidean-geometry/hyperbolic-geometry.md), the sum is less than $\pi$.

**Spherical cap.** On the unit sphere take the points within angle $\beta$ of the north pole, $0<\beta<\pi$. The area is $2\pi(1-\cos\beta)$. The boundary circle has length $2\pi\sin\beta$ and geodesic curvature $\cot\beta$, so its contribution is $2\pi\cos\beta$. The sum is $2\pi$ for every $\beta$. At $\beta=60^\circ$ the two parts are $\pi$ and $\pi$; at $90^\circ$ the boundary is a geodesic and the curvature supplies everything.

![Left: a geodesic triangle with three right angles covers one eighth of the sphere. Right: for a spherical cap of angular radius $\beta$, the curvature inside (red) and the contribution of the boundary (blue) always add up to one full turn.](../../../figures/geometry/curves-and-surfaces/triangle-and-cap.svg)

**Torus.** Rotate a circle of radius $b$ whose centre is at distance $a>b$ from the axis. With $t$ the angle on the small circle, measured from the outermost point,

$$
K=\frac{\cos t}{b(a+b\cos t)},\qquad \dd A=b(a+b\cos t)\,\dd t\,\dd\varphi ,\qquad K\,\dd A=\cos t\,\dd t\,\dd\varphi .
$$

The outer half contributes $2\pi\cdot2=4\pi$, the inner half $-4\pi$, and the total is $0=2\pi\chi$, whatever $a$ and $b$ are. A thin torus is strongly curved but has little area; the two effects compensate.

## Common mistakes

- **Dropping compactness.** An open flat disc has $K=0$ and $\chi=1$, but $0\ne2\pi$. Without its boundary circle, the missing $2\pi$ has nowhere to appear.
- **Forgetting the boundary term.** For a flat closed disc of radius $\rho$, the boundary gives $\frac1\rho\cdot2\pi\rho=2\pi$.
- **Mixing interior and exterior angles.** The formula contains $\theta=\pi-\alpha$. A flat triangle has $\sum\theta_i=2\pi$ and $\sum\alpha_i=\pi$.
- **Concluding too much.** The total is fixed, not the curvature at each point. The torus in space has points with $K>0$ and points with $K<0$.

## Where it leads

A compact connected oriented surface with $K>0$ everywhere has $2-2g>0$, so $g=0$: by the [classification of surfaces](../../topology/algebraic-topology/classification-of-surfaces.md) it is a sphere topologically. Likewise no torus, however it is bent, has curvature of one strict sign. In higher even dimensions the same idea, a curvature integral equal to a topological number, leads to the *Chern-Gauss-Bonnet theorem*, and the comparison of closed forms with topology is developed in [de Rham cohomology](../../topology/algebraic-topology/de-rham-cohomology.md).
