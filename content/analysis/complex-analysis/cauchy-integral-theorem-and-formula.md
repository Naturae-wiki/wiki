---
id: analysis/complex-analysis/cauchy-integral-theorem-and-formula
title: Cauchy integral theorem and formula
summary: Contour integrals of holomorphic functions vanish on closed loops and determine values inside the loop.
prerequisites: [analysis/complex-analysis/cauchy-riemann-equations]
tags: [complex-analysis, contour-integrals, cauchy]
aliases: [teorema integrale di Cauchy e formula integrale di Cauchy, teorema di Cauchy, formula integrale di Cauchy]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Integrals along paths in the complex plane obey a theorem with no real-variable counterpart: for holomorphic functions, integrals around closed loops vanish, and the values of the function inside a loop are fixed by its values on the loop.

## Contour integrals

If a path $C$ is parametrised by $z(s)$ for $s\in[a,b]$, then $\int_C f(z)\,\dd z = \int_a^b f(z(s))\,z'(s)\,\dd s$. For the unit circle $z = e^{i\theta}$, $\dd z = ie^{i\theta}\dd\theta$, and

$$
\oint_{|z|=1}\frac{\dd z}{z} = \int_0^{2\pi} i\,\dd\theta = 2\pi i ,
$$

whereas $\oint_{|z|=1} z^n\,\dd z = 0$ for every integer $n \ne -1$ because $\int_0^{2\pi} i e^{i(n+1)\theta}\dd\theta = 0$.

## Cauchy's integral theorem

If $f$ is [holomorphic](holomorphic-functions.md) in a simply connected region (one without holes) and $C$ is a closed contour in that region, then

$$
\oint_C f(z)\,\dd z = 0 .
$$

One proof uses [Green's theorem](../../geometry/vector-and-tensor-calculus/greens-theorem.md) and the [Cauchy-Riemann equations](cauchy-riemann-equations.md): writing $\dd z = \dd x + i\,\dd y$, the real and imaginary parts of the integral are line integrals of $u\,\dd x - v\,\dd y$ and $v\,\dd x + u\,\dd y$, and each turns into an area integral of $\pm(v_x + u_y)$ or $(u_x - v_y)$, which vanish. A consequence is path independence: $\int_{z_1}^{z_2} f\,\dd z$ depends only on the endpoints. The example $\oint\dd z/z = 2\pi i \ne 0$ does not contradict the theorem since $1/z$ is not holomorphic at $z = 0$, inside the loop.

## Cauchy's integral formula

If $f$ is holomorphic inside and on a simple closed contour $C$ traversed counterclockwise, and $z_0$ lies inside $C$, then

$$
f(z_0) = \frac{1}{2\pi i}\oint_C \frac{f(z)}{z - z_0}\,\dd z, \qquad f^{(n)}(z_0) = \frac{n!}{2\pi i}\oint_C \frac{f(z)}{(z - z_0)^{n+1}}\,\dd z .
$$

The values on the boundary determine everything inside. The second formula shows that holomorphic functions have derivatives of all orders. It also gives Liouville's theorem (a bounded entire function is constant) and the maximum modulus principle.

**Example.** Take $C: |z| = 2$ counterclockwise and $f(z) = e^z$, which is entire. Since $z_0 = 1$ lies inside,

$$
\oint_C \frac{e^z}{z - 1}\,\dd z = 2\pi i\,e = 17.08\,i ,\qquad \oint_C \frac{e^z}{(z - 1)^2}\,\dd z = 2\pi i\,f'(1) = 2\pi i\,e ,
$$

the second because $f' = e^z$ too. If instead $C$ is the circle $|z| = 1/2$, the point $z_0 = 1$ lies outside and the integral is $0$.

The figure shows why the size and shape of the contour do not matter. Between the circle $|z| = 2$ and a small circle around $z_0 = 1$ the integrand $e^z/(z-1)$ is holomorphic; joining the two circles by a cut and applying the theorem to the shaded ring shows that both integrals are equal, and letting the small circle shrink gives $2\pi i\,f(z_0)$, which is the integral formula. The values printed in the figure are computed numerically and agree with $2\pi i\,e \approx 17.08\,i$; the circle $|z| = 1/2$, which does not enclose $z_0$, gives $0$.

![Contour deformation for the integral of eᶻ/(z − 1): the circles |z| = 2 and |z − 1| = 0.4 both give 2πi·e ≈ 17.08i because the integrand is holomorphic in the shaded ring between them, while |z| = 1/2, not enclosing z₀ = 1, gives 0](../../../figures/analysis/complex-analysis/contour-shrinking.svg)

**Use in physics.** The formula underlies the evaluation of integrals through [Laurent series](laurent-series.md) and [residues](residue-theorem.md), and gives the analytic-continuation theorems used for response functions.
