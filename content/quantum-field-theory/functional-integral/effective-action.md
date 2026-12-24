---
id: quantum-field-theory/functional-integral/effective-action
title: Effective action
summary: Functional whose stationary points give the exact quantum equations of motion, generating one-particle-irreducible diagrams.
prerequisites: [quantum-field-theory/functional-integral/generating-functional]
tags: [quantum-field-theory, functional-integral, effective-action, effective-potential, one-particle-irreducible]
aliases: [azione efficace, potenziale efficace]
references:
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Section 7, eqs. 44-48: Legendre transform of W, derivative equal to minus the source, second derivative as inverse propagator, 1PI functions, classical limit."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A classical field follows from a simple rule: its action $S$ is stationary. A quantum field fluctuates, and its mean value does not in general satisfy the classical equation, because the mean of $\phi^3$ is not the cube of the mean of $\phi$. The **effective action** $\Gamma$ restores the simple rule. It is a functional of the mean field in which all fluctuations have already been taken into account, so that the exact mean field makes $\Gamma$ stationary. The picture to keep in mind comes from thermodynamics. One may describe a magnet by the field applied to it, or by its magnetization, and a Legendre transformation leads from one description to the other. Here the source $J$ plays the part of the applied field, and the mean value of $\phi$ that of the magnetization.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used. The field is a real scalar field.

## Definition

The [generating functional](generating-functional.md) $Z[J] = e^{iW[J]}$ describes the vacuum in the presence of a source $J(x)$. The mean field in that situation is

$$
\varphi(x) = \frac{\delta W[J]}{\delta J(x)} .
$$

Assume that this relation can be inverted, so that every $\varphi$ in some range belongs to one source $J$. The effective action is the [Legendre transform](../../mechanics/hamiltonian-mechanics/legendre-transform.md)

$$
\Gamma[\varphi] = W[J] - \int\dd^4x\,J(x)\varphi(x) ,
$$

where $J$ is expressed through $\varphi$. Like $S$, it is dimensionless in natural units.

**Equation of motion.** Differentiate, remembering that $J$ depends on $\varphi$:

$$
\frac{\delta\Gamma}{\delta\varphi(x)} = \int\dd^4y\,\frac{\delta W}{\delta J(y)}\frac{\delta J(y)}{\delta\varphi(x)} - \int\dd^4y\,\frac{\delta J(y)}{\delta\varphi(x)}\varphi(y) - J(x) = -J(x) ,
$$

because the first two terms are equal. Without a source, the vacuum value of the field satisfies

$$
\frac{\delta\Gamma}{\delta\varphi(x)} = 0 .
$$

It has the form of the classical equation $\delta S/\delta\phi = 0$, with $S$ replaced by $\Gamma$, and it is exact.

## Propagator and irreducible diagrams

Let $G(x, y)$ be the connected two-point function, the exact propagator. By the rules of the generating functional, $\delta^2W/\delta J(x)\delta J(y) = iG(x, y)$, and this is also $\delta\varphi(x)/\delta J(y)$. The second derivative of $\Gamma$ is $-\delta J(x)/\delta\varphi(y)$, minus the inverse of the same matrix with continuous indices. Hence

$$
\frac{\delta^2\Gamma}{\delta\varphi\,\delta\varphi} = -(iG)^{-1} = i\,G^{-1} .
$$

In momentum space the propagator found by summing chains on the [Feynman diagrams](../interactions/feynman-diagrams.md) page is $G = i/(p^2 - m^2 - \Sigma)$, so the second derivative of $\Gamma$ is

$$
\Gamma^{(2)}(p) = p^2 - m^2 - \Sigma(p^2) .
$$

The first two terms come from the classical action. The zeros of $\Gamma^{(2)}$ are the poles of the propagator, that is the squared masses of the particles.

A diagram is **one-particle irreducible**, or 1PI, if it stays connected when any single internal line is cut. External lines are removed. The chain of two tadpoles is reducible, while the double loop and the sunset are not. For the propagator to come out right, $-i\Sigma$ must be the sum of the 1PI two-point diagrams: the geometric series then produces each reducible chain once.

![Second-order corrections to the propagator in phi-to-the-fourth theory, with external lines dotted. Left: the chain falls into two pieces when the marked middle line is cut, so it is reducible and does not contribute to the effective action. Centre and right: the double loop and the sunset stay connected when any one internal line is cut, so they are irreducible](../../../figures/quantum-field-theory/functional-integral/irreducible-diagrams.svg)

**The general statement.** For three or more legs, $i\,\delta^n\Gamma/\delta\varphi^n$ is the sum of all 1PI diagrams with $n$ external lines removed. The argument has two steps.

1. Use $\Gamma$ in place of $S$ in a functional integral, and give the exponent a large factor $1/\ell$: $\int\mathcal D\phi\,\exp\frac i\ell(\Gamma[\phi] + \int J\phi)$. Propagators are then proportional to $\ell$ and vertices to $1/\ell$, so a connected diagram with $I$ lines, $V$ vertices and $L = I - V + 1$ loops is proportional to $\ell^{L-1}$. For $\ell \to 0$ only tree diagrams remain. In the same limit the integral is given by the stationary point of the exponent. There $\delta\Gamma/\delta\phi = -J$, and the exponent is $\frac i\ell W[J]$ by the definition of $\Gamma$. So $W$ is the sum of the *tree* diagrams whose lines and vertices are taken from $\Gamma$.
2. Take any connected diagram of the original theory and mark all lines whose removal disconnects it. What remains between them are 1PI pieces, and the marked lines join the pieces into a tree, in one way. So $W$ is the sum of the trees whose vertices are 1PI diagrams.

Comparing the two descriptions order by order in the number of legs identifies the vertices of $\Gamma$ with the 1PI diagrams.

## The loop expansion

Write $\phi = \varphi + \chi$ and keep terms up to second order in the fluctuation $\chi$. With $S''$ the second derivative of the action at $\varphi$, the integral over $\chi$ is Gaussian and gives $[\det(-iS'')]^{-1/2}$. To this order

$$
\Gamma[\varphi] = S[\varphi] + \frac i2\ln\det S''[\varphi] + \text{const} + (\text{two or more loops}) .
$$

**Effective potential.** For a constant $\varphi$ and a Lagrangian $\frac12\partial_\mu\phi\,\partial^\mu\phi - V(\phi)$, define $\Gamma = -\mathcal V\mathcal T\,V_\text{eff}(\varphi)$, where $\mathcal V\mathcal T$ is the volume of spacetime. The operator $S'' = -\partial_\mu\partial^\mu - V''(\varphi)$ becomes $k^2 - V''$ in momentum space. The logarithm of its determinant is $\mathcal V\mathcal T\int\frac{\dd^4k}{(2\pi)^4}\ln(k^2 - V'')$, and rotating $k^0 = ik^4$ gives

$$
V_\text{eff}(\varphi) = V(\varphi) + \frac12\int\frac{\dd^4k_E}{(2\pi)^4}\,\ln\left(k_E^2 + V''(\varphi)\right) + \cdots
$$

The meaning is direct. Integrating over $k^4$ turns the correction, up to a constant, into $\int\frac{\dd^3k}{(2\pi)^3}\,\frac12\sqrt{|\vec k|^2 + V''(\varphi)}$. This is the zero-point energy of oscillators whose squared mass is $V''(\varphi)$. In general $V_\text{eff}(\varphi)$ is the lowest energy density among the states whose mean field is $\varphi$: a constant source acts as the Lagrange multiplier that holds the mean in place. The vacuum lies at its minimum.

## Worked example 1: one variable

Use the model of the previous page: one real variable $q$ with weight $e^{-S(q)}$, $S = \frac12q^2 + \frac g{4!}q^4$. The weight is real, so the signs change: $w(J) = \ln Z(J)$, $\varphi = w'(J)$ and $\gamma(\varphi) = J\varphi - w(J)$, with $\gamma' = +J$ and $\gamma'' = 1/w''$.

**Two legs.** That page found $\langle q^2\rangle = 1 - \frac g2 + \frac{2g^2}3 - \cdots$ Its inverse is

$$
\gamma''(0) = 1 + \frac g2 - \left(\frac23 - \frac14\right)g^2 + \cdots = 1 + \frac g2 - \frac{5}{12}g^2 + \cdots
$$

The number $\frac5{12} = \frac14 + \frac16$ is the sum of the symmetry factors of the double loop and the sunset. The $\frac14$ of the chain has cancelled, as it must. For $g = 0.1$ the three terms give $1.0458$, and numerical integration gives $1.0465$.

**Four legs.** Differentiating $\gamma'' = 1/w''$ twice more gives $\gamma''''(0) = -w''''/(w'')^4$. With $w'''' = -g + \frac72g^2$ this is $g - \frac32g^2 + \cdots$. Of the coefficient $\frac72$, the part $4\cdot\frac12$ from tadpoles on the legs has gone, and the three irreducible one-loop diagrams remain.

**The whole function.** The one-loop formula is $\gamma = S(\varphi) + \frac12\ln\left(1 + \frac12g\varphi^2\right)$. With the normalization $Z(0) = 1$ both this expression and the exact $\gamma$ vanish at $\varphi = 0$. At $g = 1$ and $\varphi = 2$ the classical value is $2.667$, the one-loop value $3.216$ and the exact one $3.134$.

![Left: effective action of one variable with coupling 1, minus the classical action; the exact curve, solid, lies a little below the one-loop result, dotted, and above the classical value zero, dashed. Right: a classical action with two wells, dashed, and its exact effective action, solid, which has a single minimum at zero and is convex](../../../figures/quantum-field-theory/functional-integral/effective-action-one-variable.svg)

## Worked example 2: the mass of a scalar field

Take $V = \frac12m^2\phi^2 + \frac\lambda{4!}\phi^4$, so $V'' = m^2 + \frac\lambda2\varphi^2$. Since $\dd^2V''/\dd\varphi^2 = \lambda$, the second derivative of the one-loop term at $\varphi = 0$ is

$$
\frac\lambda2\int\frac{\dd^4k_E}{(2\pi)^4}\frac{1}{k_E^2 + m^2} = \frac{\lambda}{32\pi^2}\left[\Lambda^2 - m^2\ln\left(1 + \frac{\Lambda^2}{m^2}\right)\right] ,
$$

with a cutoff $\Lambda$ on the momentum. This is exactly the tadpole $\Sigma$ of the Feynman diagrams page. For $m = 135.0\unit{MeV}$, $\lambda = 1$ and $\Lambda = 1000\unit{MeV}$ it equals $2934\unit{MeV^2}$, and the curvature $V_\text{eff}''(0) = 21159\unit{MeV^2} = (145.5\unit{MeV})^2$. A single formula contains this diagram and all one-loop diagrams with more legs. The dependence on $\Lambda$ is removed by *renormalization*.

## Checks

- **Free field.** With $\varphi = i\int D_FJ$ and $W = \frac i2\int JD_FJ = \frac12\int J\varphi$, one finds $\Gamma = -\frac12\int J\varphi$. Since $J = (\partial_\mu\partial^\mu + m^2)\varphi$, this is the classical action. A free field has no corrections that depend on $\varphi$.
- **Classical limit.** If $\hbar$ is restored, each loop carries a factor $\hbar$, and $\Gamma \to S$ when $\hbar \to 0$.
- **Dimensions.** $V_\text{eff}$ has mass dimension 4, as has $\int\dd^4k_E$.

## Common mistakes and limits

- **Putting $\Gamma$ back into a full functional integral.** Its loops are already included. Only tree diagrams are to be built from it.
- **Confusing it with the action of an *effective field theory*.** There only the heavy or fast fluctuations are integrated out, and the light ones remain to be quantized.
- **Expecting two wells in the exact potential.** Defined through the Legendre transformation, $V_\text{eff}$ is convex. In one variable $\gamma'' = 1/w''$ is positive because $w''$ is a variance. The one-loop formula can show two wells, and where $V'' < 0$ it becomes complex. There the uniform state is unstable and the expansion about it fails.
- **Treating $\Gamma$ as local.** In general it depends on $\varphi$ at distant points and not only on the field and its derivatives at one point.

## Connections

The page applies the [Legendre transform](../../mechanics/hamiltonian-mechanics/legendre-transform.md) to the [generating functional](generating-functional.md). In statistical mechanics the counterpart of $V_\text{eff}$ is the free energy at fixed order parameter. The 1PI diagrams are the ones in which divergences are analysed in *renormalization*. A minimum of $V_\text{eff}$ away from the symmetric point signals *spontaneous symmetry breaking*.
