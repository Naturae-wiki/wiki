---
id: calculus/multivariable-calculus/change-of-variables-in-multiple-integrals
title: "Change of variables in multiple integrals"
summary: "The Jacobian determinant as a local area factor, with polar, cylindrical and spherical coordinates."
prerequisites: [calculus/multivariable-calculus/multiple-integrals, calculus/multivariable-calculus/total-derivative-and-jacobian, algebra/linear-algebra/determinants]
tags: [jacobian, polar-coordinates, spherical-coordinates]
aliases: [cambiamento di variabili negli integrali multipli, integrazione in coordinate polari]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Volume II, ch-multivar-int.tex, section Change of variables: volume under linear maps, the theorem and its hypotheses."
---
Some regions are awkward in one set of coordinates and simple in another. A disc has curved limits in $x$ and $y$, but in polar coordinates it is a rectangle: the radius runs over one interval and the angle over another. To use the simpler description one must pay a toll. Equal little rectangles in the new coordinates do not correspond to equal areas in the plane, so each must be weighted by how much the coordinate map stretches it.

That weight is the absolute value of the Jacobian determinant. It plays the part that $g'(x)$ plays in one-variable [substitution](../integrals/integration-by-substitution.md), in any number of dimensions.

## Why a determinant

Let $G(u,v)=(x(u,v),y(u,v))$. Near a point $p$ the map is close to its linear approximation, whose matrix is the [Jacobian matrix](total-derivative-and-jacobian.md) $G'(p)$. A small rectangle with sides $\Delta u$, $\Delta v$ at $p$ is sent approximately to the parallelogram with sides $G_u\,\Delta u$ and $G_v\,\Delta v$, the columns of the matrix scaled by the two lengths. The area of a parallelogram is the absolute value of the [determinant](../../algebra/linear-algebra/determinants.md) of its sides, so

$$
\text{area of the image}\;\approx\;|\det G'(p)|\,\Delta u\,\Delta v,\qquad
\det G'=\frac{\partial x}{\partial u}\frac{\partial y}{\partial v}-\frac{\partial x}{\partial v}\frac{\partial y}{\partial u}.
$$

For a linear map this is exact, and the factor is the same everywhere. Summing over many small rectangles leads to the theorem.

**Theorem.** Let $U\subset\mathbb R^n$ be open, and let $G:U\to\mathbb R^n$ be one-to-one with continuous first partial derivatives. Let $S\subset U$ be compact with a boundary of zero volume, and suppose $\det G'\neq0$ on $S$. If $f$ is continuous on $G(S)$, then

$$
\int_{G(S)}f(x)\,\dd x=\int_S f(G(u))\,|\det G'(u)|\,\dd u .
$$

The general proof controls the error of the linear approximation uniformly over $S$, and is not given here. The next section proves the most used case completely.

## Polar coordinates, with proof

Here $x=r\cos\theta$, $y=r\sin\theta$, and

$$
\det G'=\det\begin{pmatrix}\cos\theta&-r\sin\theta\\ \sin\theta&r\cos\theta\end{pmatrix}=r .
$$

**Proposition.** Let $0\le r_0<r_1$ and $\theta_0<\theta_1\le\theta_0+2\pi$, and let $D$ be the set of points with polar coordinates in $[r_0,r_1]\times[\theta_0,\theta_1]$. If $f$ is continuous on $D$, then

$$
\iint_D f\,\dd A=\int_{\theta_0}^{\theta_1}\int_{r_0}^{r_1}f(r\cos\theta,r\sin\theta)\,r\,\dd r\,\dd\theta .
$$

**Proof.** Divide both intervals, so that $D$ is cut into cells $D_{ij}$, with $r$ from $a$ to $b$ and an angle $\Delta\theta$. A circular sector of radius $r$ and angle $\Delta\theta$ has area $\tfrac12r^2\Delta\theta$. Therefore the exact area of the cell is

$$
A_{ij}=\tfrac12(b^2-a^2)\,\Delta\theta=\int_{\Delta\theta}\int_a^b r\,\dd r\,\dd\theta .
$$

Let $m_{ij}$ and $M_{ij}$ be the minimum and maximum of $f$ on the closed cell. The integral of $f$ over the cell lies between $m_{ij}A_{ij}$ and $M_{ij}A_{ij}$. So does the integral of $f(r\cos\theta,r\sin\theta)\,r$ over the corresponding rectangle, because $r\ge0$ and the integral of $r$ is $A_{ij}$. Summing over the cells, whose overlaps have zero area, the two sides of the claim differ by at most $\sum(M_{ij}-m_{ij})A_{ij}$. Since $f$ is uniformly continuous on $D$, a fine enough division makes every $M_{ij}-m_{ij}$ smaller than any given $\varepsilon>0$. The difference is then at most $\varepsilon$ times the area of $D$, for every $\varepsilon$, so it is zero. $\blacksquare$

This argument covers $r=0$ and the full turn, where the polar map is not one-to-one and the general theorem does not directly apply. The failures occur on sets of zero area, and do no harm.

![A rectangular grid in the plane of $r$ and $\theta$ and its image in the plane of $x$ and $y$. The shaded cells are equal on the left; on the right the outer one is larger, by the ratio of the mean radii.](../../../figures/calculus/multivariable-calculus/polar-cells.svg)

## Cylindrical and spherical coordinates

**Cylindrical** coordinates keep $z$ and use polar coordinates in the plane. The extra row and column contain a single $1$, so the factor is again $r$, and $\dd V=r\,\dd r\,\dd\theta\,\dd z$.

**Spherical** coordinates are the distance $\rho\ge0$, the angle $\vartheta\in[0,\pi]$ from the $z$ axis and the angle $\varphi\in[0,2\pi]$ around it:

$$
x=\rho\sin\vartheta\cos\varphi,\qquad y=\rho\sin\vartheta\sin\varphi,\qquad z=\rho\cos\vartheta .
$$

Compute the determinant in two steps. Going from $(\rho,\vartheta)$ to $(s,z)=(\rho\sin\vartheta,\rho\cos\vartheta)$, with $\varphi$ fixed, is a polar change with factor of absolute value $\rho$. Going from $(s,\varphi,z)$ to $(x,y,z)$ is the cylindrical change, with factor $s=\rho\sin\vartheta$. The matrix of a composition is the product of the matrices and determinants multiply, so

$$
\dd V=\rho^2\sin\vartheta\;\dd\rho\,\dd\vartheta\,\dd\varphi .
$$

As a check, the ball of radius $R$ has volume

$$
\int_0^{2\pi}\!\dd\varphi\int_0^\pi\!\sin\vartheta\,\dd\vartheta\int_0^R\!\rho^2\,\dd\rho=2\pi\cdot2\cdot\frac{R^3}{3}=\frac43\pi R^3 .
$$

## Worked examples

**The Gaussian integral.** On the disc of radius $R$ about the origin,

$$
\iint_{r\le R}e^{-x^2-y^2}\,\dd A=\int_0^{2\pi}\int_0^R e^{-r^2}r\,\dd r\,\dd\theta=\pi\left(1-e^{-R^2}\right).
$$

The factor $r$ is what makes the antiderivative elementary. The square $[-R,R]^2$ contains the disc of radius $R$ and is contained in the disc of radius $R\sqrt2$. By Fubini's theorem the integral over the square is the square of a single integral. Hence

$$
\pi\left(1-e^{-R^2}\right)\le\left(\int_{-R}^R e^{-x^2}\dd x\right)^2\le\pi\left(1-e^{-2R^2}\right).
$$

Letting $R\to\infty$ gives $\int_{-\infty}^{\infty}e^{-x^2}\dd x=\sqrt\pi\approx1.772$. For $R=2$ the bounds are $3.0841$ and $3.1405$, and the middle term is $3.1123$.

**An ellipse.** The map $(u,v)\mapsto(au,bv)$, with $a,b>0$, sends the unit disc to the ellipse with semi-axes $a$ and $b$. Its determinant is $ab$, so the area is $\pi ab$. For $a=b$ this is the area of a disc, as it should be.

**Choosing the variables.** Let $D$ be the parallelogram $0\le x+y\le2$, $0\le x-y\le1$, and integrate $(x+y)^2$ over it. The sides suggest $u=x+y$ and $v=x-y$, which turn $D$ into a rectangle. Solving gives $x=(u+v)/2$ and $y=(u-v)/2$, with determinant $-\tfrac12$, so the factor is $\tfrac12$ and

$$
\iint_D(x+y)^2\,\dd A=\int_0^1\int_0^2 u^2\cdot\frac12\,\dd u\,\dd v=\frac43 .
$$

The area of $D$ is $\tfrac12\cdot2=1$, so $\tfrac43$ is also the average of $u^2$ on $[0,2]$, as a direct computation confirms.

## Common mistakes and where it leads

- **Forgetting the factor.** Without $r$, the "area" of the unit disc would come out as $2\pi$ instead of $\pi$.
- **Dropping the absolute value.** Swapping $u$ and $v$ changes the sign of the determinant, but not the area.
- **Using the wrong direction.** The factor is the determinant of the old variables with respect to the new ones. If you know the inverse map, take the reciprocal.
- **Ignoring injectivity.** The map $(u,v)\mapsto(u^2-v^2,2uv)$ sends the unit disc onto itself with determinant $4(u^2+v^2)$. The integral of the determinant is $2\pi$, twice the area, because every point except the origin is covered twice.

The theorem extends the toolkit of [multiple integrals](multiple-integrals.md). Locally, the condition on the determinant is the one in the [inverse function theorem](implicit-and-inverse-function-theorems.md). The same reasoning gives the area element in [surface integrals](surface-integrals.md), and the scale factors of [curvilinear coordinates](../../geometry/vector-and-tensor-calculus/curvilinear-coordinates.md).
