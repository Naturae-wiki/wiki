---
id: analysis/complex-analysis/conformal-mappings
title: "Conformal mappings"
summary: "Holomorphic maps that keep angles, Möbius transformations, and moving a problem to a simpler region."
prerequisites: [analysis/complex-analysis/cauchy-riemann-equations]
tags: [complex-analysis, mobius-transformations, laplace-equation]
aliases: ["trasformazioni conformi", "mappe conformi", "trasformazioni di Möbius"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Guide to Cultivating Complex Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ca"
    license: "CC-BY-SA-4.0"
    note: "ca.tex, subsection Conformality and section Linear fractional transformations: angle preservation, decomposition into translations, dilations and inversion"
---

Look at a map of a city through a magnifying glass that also turns the picture. Streets become longer and point in new directions, but two streets that crossed at a right angle still do. A holomorphic function with nonzero derivative acts like this near each point: one magnification and one rotation, the same for all directions. The magnification changes from place to place, so large shapes are distorted, while tiny ones keep their form. This makes such functions useful for deforming an awkward region into a disc or a half-plane, solving a problem there, and carrying the answer back.

## Angles and the derivative

Two smooth curves through $p$ with nonzero velocities $a,b\in\mathbb{C}$ at $p$ meet at the oriented angle $\arg(b/a)$, defined modulo $2\pi$. A map $f$ that is differentiable in the real sense is **conformal at $p$** if its differential at $p$ is invertible and keeps the oriented angle between every pair of curves through $p$.

**Theorem.** Let $f$ be a continuously differentiable map (in the real sense) on an open set $U\subseteq\mathbb{C}$. Then $f$ is conformal at every point of $U$ if and only if it is [holomorphic](holomorphic-functions.md) on $U$ with $f'(z)\neq0$ for every $z\in U$.

*Proof.* Suppose $f$ is holomorphic with $f'(p)\ne0$. If $\gamma(0)=p$ and $\gamma'(0)=a$, the chain rule gives $(f\circ\gamma)'(0)=f'(p)\,a$. The images of two curves thus have velocities $f'(p)a$ and $f'(p)b$, whose ratio is still $b/a$. The angle is unchanged.

Conversely, let $L$ be the differential of $f$ at a point $p$ where $f$ is conformal. Any real-linear map of the plane can be written $L(h)=\alpha h+\beta\bar h$ with complex $\alpha,\beta$. For $h=e^{i\theta}$,

$$
\frac{L(e^{i\theta})}{e^{i\theta}}=\alpha+\beta e^{-2i\theta} .
$$

Conformality says that $L$ rotates every direction by the same angle, so the argument of this quantity does not depend on $\theta$: it stays on one ray from the origin. But as $\theta$ varies, it runs over the circle with centre $\alpha$ and radius $|\beta|$, which lies on a ray only if $\beta=0$. So $L(h)=\alpha h$, with $\alpha\neq0$ since $L$ is invertible. In terms of $f=u+iv$, the equation $\beta=\frac12(f_x+if_y)=0$ is the pair $u_x=v_y$, $u_y=-v_x$, the [Cauchy-Riemann equations](cauchy-riemann-equations.md). With continuous partial derivatives, these make $f$ holomorphic, and $f'(p)=\alpha\neq0$. $\square$

Where $f'$ vanishes, angles are not kept: $f(z)=z^2$ sends the ray at angle $\theta$ to the ray at angle $2\theta$, so at the origin angles double.

Conformality at each point is a local property. The exponential has $(e^z)'=e^z\ne0$ everywhere but takes the same value at $z$ and $z+2\pi i$. A **conformal map of $U$ onto $V$** is a holomorphic *bijection* $U\to V$; many authors reserve the word "conformal" for this case. Its inverse is again holomorphic, with derivative $1/f'$.

## Möbius transformations

A **Möbius** (or linear fractional) **transformation** is a function

$$
T(z)=\frac{az+b}{cz+d},\qquad a,b,c,d\in\mathbb{C},\quad ad-bc\ne0 .
$$

Its derivative is $T'(z)=(ad-bc)/(cz+d)^2$, never zero. On the extended plane $\mathbb{C}\cup\{\infty\}$, with $T(\infty)=a/c$ and $T(-d/c)=\infty$ when $c\neq0$, and $T(\infty)=\infty$ when $c=0$, it is a bijection. Solving $w=T(z)$ for $z$ gives the inverse $z=(dw-b)/(-cw+a)$, another Möbius transformation.

**Theorem.** A Möbius transformation sends circles and straight lines to circles and straight lines (a circle may become a line, and vice versa).

*Proof.* For $c\ne0$, division gives

$$
T(z)=\frac ac-\frac{ad-bc}{c}\cdot\frac{1}{cz+d},
$$

so $T$ is a composition of affine maps $z\mapsto\lambda z+\mu$, $\lambda\neq0$, and the inversion $z\mapsto1/z$; for $c=0$ it is affine. Affine maps rotate, scale and translate, so they keep circles and lines. For the inversion, note that every circle or line is the set of solutions of

$$
A|z|^2+\bar Bz+B\bar z+D=0,\qquad A,D\in\mathbb{R},\ B\in\mathbb{C},\ |B|^2>AD,
$$

a circle if $A\neq0$ and a line if $A=0$. Put $z=1/w$ and multiply by $|w|^2$:

$$
A+\bar B\bar w+Bw+D|w|^2=0 .
$$

This has the same form, with $A$ and $D$ exchanged and $B$ replaced by $\bar B$, and the condition $|B|^2>AD$ is unchanged. The points $0$ and $\infty$, exchanged by the inversion, fit in if $\infty$ is counted as a point of every line and of no circle: $0$ lies on the first curve exactly when $D=0$, that is, when the second is a line. $\square$

## The Cayley map: half-plane to disc

Let $T(z)=\dfrac{z-i}{z+i}$. The inequality $|T(z)|<1$ says that $z$ is closer to $i$ than to $-i$, which means $\operatorname{Im}z>0$. So $T$ maps the upper half-plane onto the open unit disc, and the real axis onto the unit circle without the point $1=T(\infty)$. Some values can be checked by hand:

$$
T(i)=0,\qquad T(0)=-1,\qquad T(1)=-i,\qquad T(-1)=i,\qquad T(1+2i)=0.4-0.2i .
$$

The figure shows the images of horizontal and vertical lines. The horizontal lines become circles through the point $1$ (with that point missing), the vertical half-lines become arcs ending at $1$ or, for $x=0$, a diameter, and the two families still cross at right angles.

![The Cayley map $T(z)=(z-i)/(z+i)$: horizontal lines (solid) and vertical half-lines (dashed) of the upper half-plane, left, and their images in the unit disc, right; the dot is $i$ and its image $0$](../../../figures/analysis/complex-analysis/cayley-map-grid.svg)

## Moving a boundary value problem

Let $f=u+iv$ be holomorphic from $U$ to $V$ and let $\Phi$ be [harmonic](harmonic-functions.md) on $V$, that is, a solution of the [Laplace equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md). Then $\Phi\circ f$ is harmonic on $U$. Differentiating twice by the chain rule and adding,

$$
\Delta(\Phi\circ f)=\Phi_{uu}\,|\nabla u|^2+2\Phi_{uv}\,\nabla u\cdot\nabla v+\Phi_{vv}\,|\nabla v|^2+\Phi_u\,\Delta u+\Phi_v\,\Delta v .
$$

By the Cauchy-Riemann equations $|\nabla u|^2=|\nabla v|^2=|f'|^2$, $\nabla u\cdot\nabla v=0$ and $\Delta u=\Delta v=0$. Hence $\Delta(\Phi\circ f)=|f'|^2\,(\Phi_{uu}+\Phi_{vv})=0$.

**Example.** Find a bounded steady temperature in the quadrant $x>0$, $y>0$, equal to $1$ on the segment $0<x<1$ of the horizontal side and $0$ on the rest of the boundary, the jump points $0$ and $1$ excluded.

The map $w=z^2$ takes the open quadrant bijectively onto the upper half-plane; the segment $(0,1)$ goes to $(0,1)$. The derivative vanishes at $z=0$, but that is a boundary point. In the half-plane, for $0<\arg w<\pi$, consider

$$
\Phi(w)=\frac{\arg(w-1)-\arg w}{\pi} .
$$

It is harmonic, being the imaginary part of a difference of logarithms divided by $\pi$. For real $w>1$ both arguments are $0$; for $0<w<1$ they are $\pi$ and $0$; for $w<0$ both are $\pi$. So the boundary values are $0,1,0$, as required. The answer is

$$
\Theta(z)=\frac{\arg(z^2-1)-\arg(z^2)}{\pi} .
$$

At $z=e^{i\pi/4}$ we have $z^2=i$, and $\Theta=(3\pi/4-\pi/2)/\pi=1/4$. The value lies between the boundary extremes $0$ and $1$, as it should for an averaged quantity.

The word "bounded" matters: adding $\operatorname{Im}z^2=2xy$, which is harmonic and zero on both sides, gives another, unbounded solution.

## Common mistakes

- **Taking $f'\neq0$ to mean injective.** It gives injectivity near each point; $e^z$ shows that it may fail globally.
- **Forgetting orientation.** The conjugation $z\mapsto\bar z$ keeps the size of angles but reverses their sense; it is not conformal in the sense used here.
- **Assuming that lengths or areas are kept.** Lengths at $z$ are multiplied by $|f'(z)|$ and areas by $|f'(z)|^2$.
- **Expecting centres to go to centres.** A Möbius transformation maps circles to circles, but in general not their centres.
- **Carrying a source term unchanged.** Poisson's equation $\Delta\Phi=\rho$ becomes $\Delta(\Phi\circ f)=|f'|^2\,\rho\circ f$.

## Where it leads

Which regions can be mapped onto the disc? The *Riemann mapping theorem*, quoted here without proof, answers: every nonempty simply connected domain except the whole plane. The plane is excluded by [Liouville's theorem](liouville-and-maximum-modulus-theorems.md), since a holomorphic map from the plane into the disc is bounded, hence constant.
