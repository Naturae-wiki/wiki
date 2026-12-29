---
id: geometry/curves-and-surfaces/gaussian-curvature
title: "Gaussian curvature"
summary: "Principal curvatures, the second fundamental form, and Gauss's discovery that their product is intrinsic."
prerequisites: [geometry/curves-and-surfaces/first-fundamental-form, algebra/linear-algebra/quadratic-forms]
tags: [curvature, theorema-egregium, surfaces]
aliases: [curvatura gaussiana, seconda forma fondamentale, theorema egregium]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Gaussian curvature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gaussian_curvature"
    license: "CC-BY-SA-4.0"
    note: "Product of principal curvatures, ratio of determinants of the two forms, sign and point types, Theorema Egregium, sphere and cylinder. Formulas are derived on this page."
---
Roll a sheet of paper into a tube: it bends, but no part of it is stretched. Try to wrap the same sheet around a ball and it creases. The tube and the ball are both curved, yet in different ways, and the paper notices the difference. **Gaussian curvature** is the number that records what the paper notices. It is defined by looking at how the surface bends in space, and Gauss's discovery is that it can be found by measuring lengths inside the surface alone.

## The second fundamental form

Let $\vec x(u,v)$ be a regular parametrised surface with three continuous derivatives and [first fundamental form](first-fundamental-form.md) $E,F,G$. Choose the unit normal
$$
\vec n=\frac{\vec x_u\times\vec x_v}{W},\qquad W=|\vec x_u\times\vec x_v|=\sqrt{EG-F^2}.
$$
Take a unit-speed curve on the surface, $\vec r(s)=\vec x(u(s),v(s))$. Differentiating twice,
$$
\ddot{\vec r}=\ddot u\,\vec x_u+\ddot v\,\vec x_v+\dot u^2\,\vec x_{uu}+2\dot u\dot v\,\vec x_{uv}+\dot v^2\,\vec x_{vv}.
$$
The first two terms are tangent to the surface. The component along $\vec n$ is therefore
$$
\ddot{\vec r}\cdot\vec n=L\dot u^2+2M\dot u\dot v+N\dot v^2,\qquad L=\vec x_{uu}\cdot\vec n,\quad M=\vec x_{uv}\cdot\vec n,\quad N=\vec x_{vv}\cdot\vec n .
$$
This expression is the **second fundamental form**, and its value on a unit tangent vector is the **normal curvature** in that direction. It depends on the direction of the curve and on nothing else about it: every curve on the surface with a given tangent is forced to bend by the same amount along $\vec n$.

## Principal curvatures

Fix a point and write $g=\begin{pmatrix}E&F\\F&G\end{pmatrix}$ and $h=\begin{pmatrix}L&M\\M&N\end{pmatrix}$. Choose an orthonormal basis of the tangent plane and let $P$ be the matrix whose columns are the components of its vectors with respect to $\vec x_u,\vec x_v$. Orthonormality says $P^TgP=I$, and in this basis the second form has the symmetric matrix $S=P^ThP$. By the theory of [quadratic forms](../../algebra/linear-algebra/quadratic-forms.md), on unit vectors its largest and smallest values are the eigenvalues $\kappa_1\ge\kappa_2$ of $S$, taken along perpendicular eigenvectors. These are the **principal curvatures**. The **Gaussian curvature** and the **mean curvature** are
$$
K=\kappa_1\kappa_2=\det S,\qquad H=\tfrac12(\kappa_1+\kappa_2)=\tfrac12\operatorname{tr}S .
$$
From $P^TgP=I$ we get $(\det P)^2=1/\det g$ and $PP^T=g^{-1}$. Hence $\det S=\det h\,(\det P)^2$ and $\operatorname{tr}S=\operatorname{tr}(hPP^T)=\operatorname{tr}(hg^{-1})$, that is
$$
K=\frac{LN-M^2}{EG-F^2},\qquad H=\frac{EN-2FM+GL}{2(EG-F^2)} .
$$
Reversing $\vec n$ changes the signs of $\kappa_1,\kappa_2$ and $H$, but not of $K$. If $K>0$ the surface bends to the same side in all directions, like a bowl. If $K<0$ it bends both ways, like a saddle.

**Example: a graph.** For $z=x^2+xy+\tfrac32y^2$ at the origin, the tangent plane is horizontal, $g=I$, and $h=\begin{pmatrix}2&1\\1&3\end{pmatrix}$. So $K=5$, $H=\tfrac52$, and the principal curvatures are $(5\pm\sqrt5)/2\approx3.618$ and $1.382$, whose product is indeed $5$.

**Sphere and cylinder.** On a sphere of radius $R$ all normal curvatures equal $1/R$ for the inward normal, so $K=1/R^2$. On a cylinder of radius $a$, again with the inward normal, the principal curvatures are $1/a$ around it and $0$ along it, so $K=0$ although $H=1/(2a)$.

## A torus, where the sign changes

Rotate a circle of radius $r$ about an axis in its plane at distance $R>r$ from its centre:
$$
\vec x(\theta,\varphi)=\big((R+r\cos\theta)\cos\varphi,\ (R+r\cos\theta)\sin\varphi,\ r\sin\theta\big).
$$
Here $E=r^2$, $F=0$, $G=(R+r\cos\theta)^2$ and, with the normal pointing into the tube, $L=r$, $M=0$, $N=(R+r\cos\theta)\cos\theta$. Therefore
$$
K=\frac{\cos\theta}{r(R+r\cos\theta)} .
$$
For $R=2$, $r=1$ this is $\tfrac13$ on the outer equator, $0$ on the top and bottom circles and $-1$ on the inner equator. As a check, when $R\to\infty$ the tube straightens into a cylinder and $K\to0$. Multiplying by the area element $r(R+r\cos\theta)$ gives $\cos\theta$, whose integral over a full turn of $\theta$ is zero: positive and negative curvature balance exactly. That is a case of the [Gauss–Bonnet theorem](gauss-bonnet-theorem.md).

![Left: section of the torus with R = 2 and r = 1 by a half-plane through its axis; K is positive on the outer half of the circle, negative on the inner half, zero at the top and bottom. Right: K as a function of the angle θ.](../../../figures/geometry/curves-and-surfaces/torus-gaussian-curvature.svg)

## Theorema Egregium

**Theorem (Gauss).** For a regular surface with three continuous derivatives, $K$ is determined by $E,F,G$ and their first and second partial derivatives. Consequently surfaces related by a local isometry have the same Gaussian curvature at corresponding points.

*Proof.* Since $\vec n=(\vec x_u\times\vec x_v)/W$, we have $W L=\vec x_{uu}\cdot(\vec x_u\times\vec x_v)$, a determinant with rows $\vec x_{uu},\vec x_u,\vec x_v$, and similarly for $M$ and $N$. The product of two such determinants is the determinant of the matrix of dot products of their rows, because $\det A\det B=\det(AB^T)$. So
$$
W^2LN=\begin{vmatrix}\vec x_{uu}\cdot\vec x_{vv}&\vec x_{uu}\cdot\vec x_u&\vec x_{uu}\cdot\vec x_v\\ \vec x_u\cdot\vec x_{vv}&E&F\\ \vec x_v\cdot\vec x_{vv}&F&G\end{vmatrix},\qquad
W^2M^2=\begin{vmatrix}\vec x_{uv}\cdot\vec x_{uv}&\vec x_{uv}\cdot\vec x_u&\vec x_{uv}\cdot\vec x_v\\ \vec x_u\cdot\vec x_{uv}&E&F\\ \vec x_v\cdot\vec x_{uv}&F&G\end{vmatrix}.
$$
The entries containing a first derivative follow by differentiating $E,F,G$:
$$
\begin{aligned}
&\vec x_{uu}\cdot\vec x_u=\tfrac12E_u, &&\vec x_{uv}\cdot\vec x_u=\tfrac12E_v, &&\vec x_{uu}\cdot\vec x_v=F_u-\tfrac12E_v,\\
&\vec x_{vv}\cdot\vec x_v=\tfrac12G_v, &&\vec x_{uv}\cdot\vec x_v=\tfrac12G_u, &&\vec x_{vv}\cdot\vec x_u=F_v-\tfrac12G_u .
\end{aligned}
$$
In the two determinants the top-left entries are multiplied by the same cofactor $EG-F^2=W^2$. Hence in the difference $W^2(LN-M^2)$ they enter only through $\vec x_{uu}\cdot\vec x_{vv}-\vec x_{uv}\cdot\vec x_{uv}$. To find it, differentiate $\vec x_{uu}\cdot\vec x_v$ with respect to $v$ and $\vec x_{uv}\cdot\vec x_v$ with respect to $u$, and subtract; the terms $\vec x_{uuv}\cdot\vec x_v$ cancel:
$$
\vec x_{uu}\cdot\vec x_{vv}-\vec x_{uv}\cdot\vec x_{uv}=\big(F_u-\tfrac12E_v\big)_v-\big(\tfrac12G_u\big)_u=F_{uv}-\tfrac12E_{vv}-\tfrac12G_{uu}.
$$
Everything in $W^2(LN-M^2)$ is now expressed through $E,F,G$ and their derivatives, and $K=W^2(LN-M^2)/W^4$. A local isometry gives parametrisations with equal $E,F,G$, hence equal $K$. $\blacksquare$

**A useful case.** Suppose $E=1$, $F=0$ and $G=\gamma(u,v)^2$ with $\gamma>0$. Only the difference of the two top-left entries matters, and here it is $-\tfrac12G_{uu}$; so we may put $-\tfrac12G_{uu}$ in that corner of the first determinant and $0$ in that of the second. They become $-\tfrac12G_{uu}G$ and $-\tfrac14G_u^2$, and
$$
K=\frac{-\tfrac12GG_{uu}+\tfrac14G_u^2}{G^2}=-\frac{\gamma_{uu}}{\gamma},
$$
using $G_u=2\gamma\gamma_u$ and $G_{uu}=2\gamma_u^2+2\gamma\gamma_{uu}$. For a sphere with $u$ the distance from the pole, $\gamma=R\sin(u/R)$ and $K=1/R^2$, as before, this time with no reference to the normal. For the plane in polar coordinates $\gamma=u$ and $K=0$.

It follows that no map with three continuous derivatives from an open piece of a sphere to the plane can keep all lengths of curves, even after rescaling by a constant: a scale factor $c$ divides $K$ by $c^2$ and cannot turn $1/R^2$ into $0$.

## Common mistakes

- **Thinking that $K=0$ means flat in space.** A cylinder has $K=0$ and is visibly bent; its bending shows in $H$.
- **Believing that every curvature is intrinsic.** The plane and the cylinder are locally isometric but have different $H$, and different principal curvatures. The product $\kappa_1\kappa_2$ survives; the factors do not.
- **Reading the theorem backwards.** Equal $K$ at corresponding points does not make a map an isometry. The surfaces $(u\cos v,u\sin v,\ln u)$ and $(u\cos v,u\sin v,v)$, with $u>0$, both have $K=-1/(1+u^2)^2$, but $E=1+1/u^2$ on the first and $E=1$ on the second.
- **Using $K=LN-M^2$.** The denominator $EG-F^2$ equals $1$ only for special coordinates.

## Where it leads

Since $K$ belongs to the surface and not to its position in space, it governs the behaviour of [geodesics on surfaces](geodesics-on-surfaces.md). Surfaces with $H=0$ are the [minimal surfaces](minimal-surfaces.md). In higher dimensions the same intrinsic idea becomes the [curvature](../differential-geometry/curvature.md) of a manifold.
