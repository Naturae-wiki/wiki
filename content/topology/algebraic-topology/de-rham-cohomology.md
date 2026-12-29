---
id: topology/algebraic-topology/de-rham-cohomology
title: "De Rham cohomology"
summary: "Closed forms modulo exact ones, a way to detect holes with calculus."
prerequisites: [geometry/differential-geometry/differential-forms, topology/algebraic-topology/cohomology]
tags: [topology, differential-forms, cohomology]
aliases: ["Coomologia di de Rham", "Forme chiuse ed esatte"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Application of cohomology, sections de Rham cohomology and Graded rings: definition, de Rham's theorem, wedge product on classes, torus."
---

In a first course on vector fields one learns a test: if a plane field has zero curl, look for a potential. On the whole plane the search succeeds. On a plane with a point removed it may fail, even though the curl is zero everywhere. The failure is not a defect of the field alone. It says that the region has a hole.

De Rham cohomology turns this into a definition. It counts, in each dimension, the fields that pass the local test for having a potential, and treats two of them as equal when their difference really has one. What remains depends on the shape of the space.

## Closed and exact forms

Let $M$ be a smooth manifold, for example an open subset of $\mathbb R^n$. Let $\Omega^k(M)$ be the real vector space of smooth [differential forms](../../geometry/differential-geometry/differential-forms.md) of degree $k$ and $\dd:\Omega^k(M)\to\Omega^{k+1}(M)$ the exterior derivative. A form $\omega$ is

- **closed** if $\dd\omega=0$;
- **exact** if $\omega=\dd\eta$ for some form $\eta$ of degree $k-1$ defined on all of $M$.

Since $\dd\dd=0$, every exact form is closed. The **de Rham cohomology** of $M$ is the quotient

$$
H^k_{\mathrm{dR}}(M)=\frac{\{\text{closed }k\text{-forms on }M\}}{\{\text{exact }k\text{-forms on }M\}} .
$$

It is a real vector space. In degree $0$ there are no exact forms except zero, and a closed $0$-form is a function with zero differential, hence constant on each connected component. If $M$ is connected, $H^0_{\mathrm{dR}}(M)\cong\mathbb R$.

A smooth map $f:M\to N$ pulls forms back, and $f^*\dd=\dd f^*$, so it induces linear maps $H^k_{\mathrm{dR}}(N)\to H^k_{\mathrm{dR}}(M)$.

## No holes, no classes: the Poincaré lemma

**Lemma.** Let $M\subseteq\mathbb R^n$ be open and star-shaped about the origin: with $x$ it contains $tx$ for $0\le t\le1$. Then every closed $1$-form on $M$ is exact.

*Proof.* Write $\omega=\sum_i\omega_i\,\dd x_i$. Closed means $\partial_j\omega_i=\partial_i\omega_j$ for all $i,j$. Integrate along the segment from the origin:

$$
f(x)=\int_0^1\sum_i\omega_i(tx)\,x_i\,\dd t .
$$

Differentiate under the integral sign, which is allowed since everything is smooth on a compact interval:

$$
\partial_jf(x)=\int_0^1\Big(\omega_j(tx)+\sum_i t\,x_i\,(\partial_j\omega_i)(tx)\Big)\dd t .
$$

Replace $\partial_j\omega_i$ by $\partial_i\omega_j$. By the chain rule the integrand is then $\frac{\dd}{\dd t}\big(t\,\omega_j(tx)\big)$, so the integral is $\omega_j(x)$. Hence $\dd f=\omega$. $\square$

The same statement holds for closed $k$-forms with $k\ge1$, by a similar integration that we do not carry out. The star shape is used at one precise place: the segment from the origin to $x$ must stay in $M$.

## The circle

**Proposition.** $H^1_{\mathrm{dR}}(S^1)\cong\mathbb R$, through $\omega\mapsto\int_{S^1}\omega$.

*Proof.* A $1$-form on the circle is $\omega=g(\theta)\,\dd\theta$ with $g$ smooth and of period $2\pi$. It is closed, because there are no nonzero $2$-forms on a curve. The map $\omega\mapsto\int_0^{2\pi}g\,\dd\theta$ is linear, and surjective because $\dd\theta$ goes to $2\pi$.

If $\omega=\dd h$ with $h$ periodic, the integral is $h(2\pi)-h(0)=0$. Conversely, let the integral be zero and put $h(\theta)=\int_0^\theta g(s)\,\dd s$. Then

$$
h(\theta+2\pi)-h(\theta)=\int_\theta^{\theta+2\pi}g(s)\,\dd s=0,
$$

so $h$ is a function on the circle and $\dd h=\omega$. The kernel is therefore the exact forms. $\square$

Despite its name, $\dd\theta$ is not exact: the angle $\theta$ is not a single-valued function on the circle.

## Worked example: the punctured plane

On $M=\mathbb R^2\setminus\{0\}$ take

$$
\omega=\frac{(x-y)\,\dd x+(x+y)\,\dd y}{x^2+y^2}.
$$

**It is closed.** Write $\omega=P\,\dd x+Q\,\dd y$ and $\rho=x^2+y^2$. Then

$$
\partial_xQ=\frac{\rho-2x(x+y)}{\rho^2}=\frac{y^2-x^2-2xy}{\rho^2},\qquad
\partial_yP=\frac{-\rho-2y(x-y)}{\rho^2}=\frac{y^2-x^2-2xy}{\rho^2},
$$

and the two agree.

**It is not exact.** On the circle $x=R\cos s$, $y=R\sin s$ we have

$$
\omega=\big[(\cos s-\sin s)(-\sin s)+(\cos s+\sin s)\cos s\big]\dd s=\dd s ,
$$

so the integral over one turn is $2\pi$, for every radius $R$. An exact form would give $0$ on a closed curve.

**Which class is it?** Split the form as

$$
\omega=\frac{x\,\dd x+y\,\dd y}{x^2+y^2}+\frac{-y\,\dd x+x\,\dd y}{x^2+y^2}=\dd\big(\log\sqrt{x^2+y^2}\big)+\omega_0 .
$$

The first part is exact, so $\omega$ and $\omega_0$ define the same class. The form $\omega_0$ is the usual "$\dd\theta$".

![The field of the closed form omega zero around the missing origin. Its integral is 2 pi on the red loop, which goes round the hole, and 0 on the blue loop, which does not.](../../../figures/topology/algebraic-topology/closed-not-exact.svg)

Restrict the form to the half plane $x>0$, which is star-shaped about $(1,0)$. There $\omega_0=\dd\arctan(y/x)$ is exact. So exactness is a property of a form *together with its domain*.

## Integrals over cycles and de Rham's theorem

Why do closed forms modulo exact ones measure holes? By Stokes' theorem, for a closed form $\omega$ of degree $k$, a smooth $k$-cycle $c$ and a smooth $(k+1)$-chain $b$,

$$
\int_{\partial b}\omega=\int_b\dd\omega=0,\qquad\int_c\dd\eta=\int_{\partial c}\eta=0 .
$$

The integral over $c$ therefore depends just on the class of $\omega$ and on the homology class of $c$. So each de Rham class gives a linear function on real homology, which is an element of singular [cohomology](cohomology.md) with real coefficients. (Here we use, without proof, that real homology can be computed with smooth chains.)

**Theorem (de Rham).** For every smooth manifold $M$ this map is an isomorphism $H^k_{\mathrm{dR}}(M)\cong H^k(M;\mathbb R)$.

We do not prove it. The computations above are instances: a star-shaped set has no $H^1$, and the circle has one dimension. A striking consequence is that the left side, defined with derivatives, does not depend on the smooth structure, only on the topological space.

Products match too. If $\alpha$ is closed of degree $k$ and $\beta$ is closed, then $\dd(\alpha\wedge\beta)=\dd\alpha\wedge\beta+(-1)^k\alpha\wedge\dd\beta=0$. If moreover $\alpha=\dd\eta$, then $\alpha\wedge\beta=\dd(\eta\wedge\beta)$ is exact. So the wedge product is defined on classes, and under de Rham's isomorphism it corresponds to the cup product, a fact we also quote. On the torus $\mathbb R^2/\mathbb Z^2$ the forms $\dd x$ and $\dd y$ are closed, and their product $\dd x\wedge\dd y$ has integral $1$ over the torus, so it is not exact. This is the nonzero cup product of the torus, found with one integral.

## Common mistakes and where it leads

- **"Closed implies exact."** In degree $k\ge1$ this is true on star-shaped domains and false in general, as $\omega_0$ shows.
- **"A domain with a hole has non-exact closed 1-forms."** The kind of hole matters. In $\mathbb R^3$ minus a point every closed $1$-form is exact, since loops can be slipped off the point; the hole appears in degree $2$.
- **Looking for torsion.** De Rham cohomology is a real vector space, so it does not see groups such as $\mathbb Z/2$. For the projective plane it vanishes in degrees $1$ and $2$.
- **Trusting the notation $\dd\theta$.** It is the name of a form, not the differential of a global function.

For larger spaces one cuts the manifold into simple open sets and uses a [Mayer-Vietoris sequence](mayer-vietoris-sequence.md) for forms. In the plane, the period of $\omega_0$ along a closed curve that avoids the origin is $2\pi$ times its winding number, the circle case of the [degree of a map](degree-of-a-map.md).
