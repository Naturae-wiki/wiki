---
id: geometry/euclidean-geometry/hyperbolic-geometry
title: "Hyperbolic geometry"
summary: "A plane with many parallels through a point, its disc and half-plane models, and areas from angles."
prerequisites: [geometry/euclidean-geometry/spherical-geometry, analysis/complex-analysis/conformal-mappings, calculus/functions-and-numbers/hyperbolic-functions]
tags: [hyperbolic-plane, non-euclidean-geometry, parallel-postulate]
aliases: [geometria iperbolica, piano iperbolico, semipiano di Poincaré]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Hyperbolic geometry"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hyperbolic_geometry"
    license: "CC-BY-SA-4.0"
    note: "Parallel axiom, lines of the disc and half-plane models, Möbius isometries, area as defect, ideal triangles."
  - title: "Guide to Cultivating Complex Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ca"
    license: "CC-BY-SA-4.0"
    note: "Section on linear fractional transformations: the map from the upper half-plane to the unit disc."
---
In the Euclidean plane, through a point outside a line there passes exactly one parallel to it. On a sphere there are none. Hyperbolic geometry is the third possibility: through the point pass infinitely many lines that never meet the given one. The other axioms of Euclidean geometry are kept.

This is not a game with words. We can build such a plane inside the ordinary one by changing the way lengths are measured. Imagine a region where a ruler shrinks as it approaches the border, so that the border is infinitely far away. The shortest paths then bend, and those bent curves are the "straight lines" of the new geometry.

## The half-plane model

The points are the complex numbers $z=x+iy$ with $y>0$, the **upper half-plane** $\mathbb H$. A curve has **hyperbolic length**

$$
L=\int\frac{\sqrt{\dd x^2+\dd y^2}}{y}=\int\frac{|\dd z|}{\operatorname{Im}z},
$$

so a Euclidean step of given size counts for more when it is close to the real axis. Lengths are rescaled equally in all directions at each point, therefore hyperbolic angles are the same as Euclidean ones.

**Many motions.** For real $a,b,c,d$ with $ad-bc=1$ the Möbius map

$$
f(z)=\frac{az+b}{cz+d}
$$

sends $\mathbb H$ onto itself and keeps hyperbolic lengths. Indeed

$$
\operatorname{Im}f(z)=\frac{\operatorname{Im}\bigl((az+b)(c\bar z+d)\bigr)}{|cz+d|^2}=\frac{(ad-bc)\operatorname{Im}z}{|cz+d|^2}=\frac{\operatorname{Im}z}{|cz+d|^2},\qquad f'(z)=\frac{1}{(cz+d)^2},
$$

so $|f'(z)|/\operatorname{Im}f(z)=1/\operatorname{Im}z$, which says that the integrand does not change. The inverse has the same form. These maps are [conformal](../../analysis/complex-analysis/conformal-mappings.md) and send circles and lines to circles and lines.

## Lines and distance

**Theorem.** The shortest paths of $\mathbb H$ are the arcs of vertical half-lines and of half-circles with centre on the real axis. The distance satisfies

$$
\cosh d(z,w)=1+\frac{|z-w|^2}{2\operatorname{Im}z\,\operatorname{Im}w}.
$$

*Proof.* Take first two points $ip$ and $iq$ with $0<p<q$. For any path between them

$$
L\ge\int\frac{|\dd y|}{y}\ge\ln\frac qp ,
$$

with equality exactly when $\dd x=0$ throughout and $y$ never decreases, that is for the vertical segment. So $d(ip,iq)=\ln(q/p)$, and the segment is the only shortest path.

Two points on a different vertical line are brought to the imaginary axis by a translation $z\mapsto z+b$. Two points with different real parts lie on one half-circle centred on the real axis, with end points $r<s$. The map $z\mapsto\frac{z-r}{s-z}$ has positive determinant $s-r$, so after dividing the coefficients by $\sqrt{s-r}$ it is one of the motions above. It sends $r$ to $0$ and $s$ to $\infty$. The image of the half-circle is part of a line through $0$, orthogonal to the real axis because angles are kept: the imaginary axis. Hence the half-circle is the shortest path.

For the formula, on the imaginary axis the [hyperbolic cosine](../../calculus/functions-and-numbers/hyperbolic-functions.md) gives

$$
\cosh\ln\frac qp=\frac12\left(\frac qp+\frac pq\right)=1+\frac{(q-p)^2}{2pq},
$$

as claimed. The right-hand side of the theorem is unchanged by motions, since

$$
f(z)-f(w)=\frac{z-w}{(cz+d)(cw+d)}
$$

and the factors cancel against those of the imaginary parts. Every pair of points can be moved to the imaginary axis, so the formula holds for all. $\square$

**The parallels.** Let the line be the imaginary axis and the point $P=1+i$. The vertical line $x=1$ passes through $P$ and misses the axis. So does each half-circle through $P$ whose end points are both positive: with centre $m$ and radius $\sqrt{(m-1)^2+1}$ this happens for every $m>1$. There are infinitely many.

![Half-plane model: the vertical line on the left and, through the point $P$, four hyperbolic lines that never meet it (blue) and one that does (red).](../../../figures/geometry/euclidean-geometry/hyperbolic-parallels.svg)

## The disc model

The map $w=\dfrac{z-i}{z+i}$ sends $\mathbb H$ onto the unit disc $|w|<1$, with $i$ going to the centre. From

$$
1-|w|^2=\frac{4\operatorname{Im}z}{|z+i|^2},\qquad |\dd w|=\frac{2\,|\dd z|}{|z+i|^2}
$$

we get $\dfrac{|\dd z|}{\operatorname{Im}z}=\dfrac{2\,|\dd w|}{1-|w|^2}$. The disc with this second length element is therefore the same geometry, drawn differently: the **Poincaré disc**. Its lines are the diameters and the arcs of circles that meet the boundary at right angles. A point at Euclidean distance $\rho$ from the centre has hyperbolic distance

$$
\int_0^\rho\frac{2\,\dd t}{1-t^2}=\ln\frac{1+\rho}{1-\rho},
$$

which tends to infinity as $\rho\to1$. For $\rho=\frac12$ it is $\ln3\approx1.0986$.

## Area is what the angles lack

The area element of $\mathbb H$ is $\dd x\,\dd y/y^2$. Allow triangles to have **ideal vertices**, points on the border (the real axis and $\infty$), where the angle is $0$.

**Theorem.** A hyperbolic triangle with angles $\alpha,\beta,\gamma$ has area $\pi-(\alpha+\beta+\gamma)$.

*Proof.* *One ideal vertex.* A motion takes the ideal vertex to $\infty$; a vertex at a real point $r$ is sent there by $z\mapsto-1/(z-r)$. Two sides are now vertical, and a translation and a scaling $z\mapsto\lambda z$, $\lambda>0$, put the third on the unit circle. The radius is perpendicular to the circle, and so the vertices are $e^{i(\pi-\alpha)}$ on the left and $e^{i\beta}$ on the right, where $\alpha,\beta$ are the angles. The area is

$$
\int_{-\cos\alpha}^{\cos\beta}\int_{\sqrt{1-x^2}}^\infty\frac{\dd y}{y^2}\,\dd x=\int_{-\cos\alpha}^{\cos\beta}\frac{\dd x}{\sqrt{1-x^2}}=(\pi-\alpha)-\beta .
$$

*No ideal vertex.* Prolong the side $AB$ beyond $B$ to its ideal end $\Omega$. Let $\delta$ be the angle at $C$ between $CB$ and $C\Omega$. The triangle $AC\Omega$ has angles $\alpha,\gamma+\delta,0$, and $BC\Omega$ has angles $\pi-\beta,\delta,0$. The area of $ABC$ is the difference:

$$
\bigl(\pi-\alpha-\gamma-\delta\bigr)-\bigl(\pi-(\pi-\beta)-\delta\bigr)=\pi-\alpha-\beta-\gamma .
$$

*Two or three ideal vertices.* If $B$ and $C$ are ideal and $A$ is not, choose a point $D$ inside the side $BC$. The line $AD$ cuts the triangle into two with one ideal vertex each; their areas add to $2\pi-\alpha-\pi=\pi-\alpha$, because the angles at $D$ add to $\pi$. With three ideal vertices, cut from one of them to a point of the opposite side: the two pieces have areas adding to $2\pi-\pi=\pi$. $\square$

So angle sums are below $\pi$, and no triangle has area above $\pi$, however long its sides. Compare the [sphere](spherical-geometry.md) of radius $1$, where the area is the angle sum minus $\pi$.

## A worked example

Take $z=i$ and $w=2+i$. The formula gives $\cosh d=1+\frac42=3$, so $d=\ln(3+\sqrt8)\approx1.763$. The horizontal segment between them has length $\int_0^2\dd x=2$, which is longer. The true line is the half-circle with centre $1$ and radius $\sqrt2$. Parametrized by the angle $\theta$ from $\frac\pi4$ to $\frac{3\pi}4$, it has length $\int\dd\theta/\sin\theta=2\ln(1+\sqrt2)\approx1.763$, in agreement.

Join both points to $\infty$ by vertical lines. At $i$ the radius of the half-circle makes $45^\circ$ with the horizontal, so the tangent makes $45^\circ$ with the vertical; the same holds at $w$. The area must be $\pi-\frac\pi4-\frac\pi4-0=\frac\pi2$. Direct check:

$$
\int_{-1}^1\frac{\dd t}{\sqrt{2-t^2}}=2\arcsin\frac1{\sqrt2}=\frac\pi2 .
$$

## Common mistakes and where this leads

- **Reading lengths off the picture.** The points $i$ and $2i$ are as far apart as $0.01i$ and $0.02i$: both distances are $\ln2$.
- **Taking the border as part of the plane.** Points of the real axis, or of the unit circle, are at infinite distance.
- **Expecting similar triangles.** The angles fix the area, so a triangle cannot be enlarged with its angles unchanged.
- **Thinking that the two models are two geometries.** The map between them keeps all lengths and angles.

The length element of $\mathbb H$ is an example of a [first fundamental form](../curves-and-surfaces/first-fundamental-form.md). Its [Gaussian curvature](../curves-and-surfaces/gaussian-curvature.md) is $-1$ everywhere, and the area theorem becomes a case of the [Gauss–Bonnet theorem](../curves-and-surfaces/gauss-bonnet-theorem.md).
