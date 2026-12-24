---
id: quantum-field-theory/non-abelian-gauge-theories/faddeev-popov-ghosts
title: Faddeev-Popov ghosts
summary: Unphysical fields introduced when fixing the gauge in the path integral to restore unitarity and gauge independence.
prerequisites: [quantum-field-theory/non-abelian-gauge-theories/yang-mills-theory, quantum-field-theory/functional-integral/grassmann-variables]
tags: [quantum-field-theory, gauge-theory, ghosts, gauge-fixing, path-integral]
aliases: [fantasmi di Faddeev-Popov, campi fantasma]
references:
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Section 9: insertion of unity, determinant as an integral over anticommuting fields, gauge and ghost propagators, minus sign of ghost loops, decoupling in the abelian case."
  - title: An introduction to gauge theories and group theory in particle physics
    author: Hao-Lin Li, Hao Sun, Ming-Lei Xiao, Jiang-Hao Yu
    url: https://arxiv.org/abs/2602.01258
    license: CC-BY-4.0
    note: "Section 3.3: Faddeev-Popov determinant for the covariant gauge, average over the gauge condition, gauge-fixing term; reference to the 1967 paper."
  - title: Faddeev–Popov ghost
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Faddeev%E2%80%93Popov_ghost
    license: CC-BY-SA-4.0
    note: Checked the 1967 paper, the violation of the spin-statistics relation and the absence of a coupling in abelian theories.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A gauge theory describes each physical situation many times over: potentials related by a gauge transformation mean the same thing. A path integral over all potentials counts every situation once for each of its descriptions, which gives an infinite factor and a propagator that does not exist. The cure is to keep one description of each situation by imposing a gauge condition. Doing this correctly requires a weight that measures how the condition cuts through the set of equivalent potentials. In a non-abelian theory this weight depends on the gauge field, and it can be written as the effect of additional fields. These are the **Faddeev–Popov ghosts**, introduced by Ludvig Faddeev and Victor Popov in 1967. No detector registers them. They appear in closed loops, where they remove the contribution of the unphysical polarizations of the gauge field.

Natural units $\hbar = c = 1$, the metric $\operatorname{diag}(1,-1,-1,-1)$ and the conventions of the page on [Yang–Mills theory](yang-mills-theory.md) are used: $D_\mu = \partial_\mu + igA^a_\mu T^a$, with coupling $g$, generators $T^a$ and structure constants $f^{abc}$.

## The idea in two dimensions

Take the ordinary integral $I = \int\dd x\,\dd y\,e^{-(x^2+y^2)} = \pi$. The integrand is invariant under rotations, which here play the part of gauge transformations. The set of points related by a rotation, a circle, is called an **orbit**. We want to integrate over one representative of each orbit, selected by a condition $G(x, y) = 0$, and multiply by the length $2\pi$ of the group.

Inserting $\delta(G)$ alone is wrong. For $G = y$ it gives $\int\dd x\,e^{-x^2} = 1.772$, and for $G = y - \frac12x^2$ it gives $\int\dd x\,e^{-x^2-x^4/4} = 1.583$. The result depends on the condition. The correct weight follows from the rule $\int\dd\theta\,\delta(G(\theta))\,|\partial G/\partial\theta| = 1$ for each zero of $G$ along the orbit. A rotation by a small $\theta$ changes $x$ by $-y\theta$ and $y$ by $x\theta$. Hence

$$
\left|\frac{\partial G}{\partial\theta}\right| = |x| \ \text{ for } G = y, \qquad
\left|\frac{\partial G}{\partial\theta}\right| = |x|\,(1 + y) \ \text{ for } G = y - \tfrac12x^2 .
$$

With this factor the first integral becomes $\int\dd x\,|x|\,e^{-x^2} = 1$, and the second becomes $\int\dd x\,|x|(1 + \frac12x^2)\,e^{-x^2-x^4/4} = 1$, as the substitution $u = x^2 + \frac14x^4$ shows. Both conditions now agree. Each meets every circle twice, as in the left panel of the figure, so $I = \frac12\cdot2\pi\cdot1 = \pi$.

![Left: circles are orbits of equivalent points; the condition y = 0, solid line with dots, and the condition y = x²/2, dashed line with squares, each cross every circle twice. Right: divergent part of the gluon self-energy in Feynman gauge; the coefficients of k²g (filled) and of −kk (open) are 1.58 and 1.83 for the gluon loop, 0.08 and −0.17 for the ghost loop, and both 1.67 for the sum](../../../figures/quantum-field-theory/non-abelian-gauge-theories/gauge-orbits-and-ghost-loop.svg)

## The determinant in field theory

Now the integration variable is $A^a_\mu(x)$, and the group element is given by functions $\Lambda^a(x)$. An infinitesimal transformation is

$$
\delta A^a_\mu = \partial_\mu\Lambda^a + gf^{abc}\Lambda^bA^c_\mu \equiv (D_\mu\Lambda)^a .
$$

Choose the covariant condition $G^a = \partial^\mu A^a_\mu - w^a$, where $w^a(x)$ are arbitrary given functions. Its change is $\delta G^a = \partial^\mu(D_\mu\Lambda)^a$. The factor $|\partial G/\partial\theta|$ becomes the determinant of a matrix whose indices are the points and the group labels:

$$
\Delta[A] = \det(\partial^\mu D_\mu) .
$$

This is the **Faddeev–Popov determinant**. The measure $\mathcal DA$ and the action $S[A]$ are gauge invariant, so a change of variables makes the integrand independent of $\Lambda$. The integral over the group separates as a constant factor, which cancels in normalized correlation functions of gauge-invariant quantities. What remains is

$$
Z = \int\mathcal DA\;\Delta[A]\;\delta(\partial^\mu A^a_\mu - w^a)\;e^{iS[A]} .
$$

**The gauge-fixing term.** The left side does not depend on $w$. We may therefore average over $w$ with the weight $\exp\big(-\frac{i}{2\xi}\int\dd^4x\,w^aw^a\big)$, where $\xi$ is any nonzero real number. The delta function sets $w^a = \partial^\mu A^a_\mu$, and the Lagrangian density acquires the term $-\frac1{2\xi}(\partial^\mu A^a_\mu)^2$.

**The ghost fields.** According to the page on [Grassmann variables](../functional-integral/grassmann-variables.md), a determinant in the numerator is a Gaussian integral over anticommuting variables. Introduce for each generator two Grassmann fields without spinor or vector index, the **ghost** $c^a(x)$ and the **antighost** $\bar c^a(x)$. Up to a constant,

$$
\det(\partial^\mu D_\mu) = \int\mathcal D\bar c\,\mathcal Dc\;\exp\left(i\int\dd^4x\,\mathcal L_\text{gh}\right), \qquad \mathcal L_\text{gh} = -\bar c^a\,\partial^\mu(D_\mu c)^a .
$$

After an integration by parts the complete Lagrangian density is

$$
\mathcal L = -\tfrac14F^a_{\mu\nu}F^{a\,\mu\nu} + \bar\psi(i\gamma^\mu D_\mu - m)\psi - \tfrac1{2\xi}(\partial^\mu A^a_\mu)^2 + (\partial^\mu\bar c^a)(\partial_\mu c^a) + gf^{abc}(\partial^\mu\bar c^a)\,c^bA^c_\mu ,
$$

where $\psi$ is the matter field of mass $m$.

## Feynman rules

The part quadratic in $A$ now has an inverse, and the propagators for momentum $k$ are

$$
\text{gluon: } \frac{-i\delta^{ab}}{k^2 + i\epsilon}\left[g_{\mu\nu} - (1 - \xi)\frac{k_\mu k_\nu}{k^2}\right], \qquad
\text{ghost: } \frac{i\delta^{ab}}{k^2 + i\epsilon} .
$$

The choice $\xi = 1$ is the **Feynman gauge** and the limit $\xi \to 0$ the **Landau gauge**. The ghost propagator is that of a massless scalar. The last term of $\mathcal L$ gives a vertex $-gf^{abc}p^\mu$, where a ghost with index $b$ enters, a ghost with index $a$ and momentum $p$ leaves, and a gluon has indices $c$ and $\mu$. As for any Grassmann field, **each closed ghost loop has a factor $-1$**. A scalar field that anticommutes violates the connection between spin and statistics. This is allowed because the ghosts are not among the physical states.

## Worked example: the gluon self-energy

The gluon self-energy $\Pi^{ab}_{\mu\nu}(k)$ is the one-loop correction to the gluon propagator, without its external lines. In QED the corresponding correction satisfies $k^\mu\Pi_{\mu\nu} = 0$, so it does not create unphysical photons. Consider a theory of gluons alone, with gauge group SU($N$), and take in Feynman gauge the part that grows as the logarithm of a high-energy cutoff $M$. This is the term multiplied by $\delta^{ab}\frac{g^2N}{16\pi^2}\ln\frac{M^2}{|k^2|}$. Direct evaluation gives, up to a common factor,

| diagram | coefficient |
|---|---|
| gluon loop | $\frac{19}{12}\,k^2g_{\mu\nu} - \frac{22}{12}\,k_\mu k_\nu$ |
| ghost loop | $\frac{1}{12}\,k^2g_{\mu\nu} + \frac{2}{12}\,k_\mu k_\nu$ |
| sum | $\frac{20}{12}\,(k^2g_{\mu\nu} - k_\mu k_\nu)$ |

The diagram with one four-gluon vertex has no such logarithm. Contract with $k^\mu$. The gluon loop leaves $(\frac{19}{12} - \frac{22}{12})k^2k_\nu = -\frac14k^2k_\nu$, which is not zero. The ghost loop leaves $(\frac1{12} + \frac2{12})k^2k_\nu = +\frac14k^2k_\nu$. The two cancel exactly. The ghost loop is small, about 5% of the sum in the first coefficient, but without it the self-energy would mix physical and unphysical gluons. The right panel of the figure shows the numbers.

## Why unitarity needs them

In Feynman gauge a gluon line carries four polarizations, because its numerator is $-g_{\mu\nu}$. A real gluon has two. When a loop is cut, unitarity relates its imaginary part to the probability of producing the particles in it, which must be the two physical polarizations only. In QED the other two cancel each other, because the amplitude for emitting a photon vanishes when $\epsilon_\mu$ is replaced by $k_\mu$. In Yang–Mills theory the amplitude $\mathcal M^{\mu\nu}$ for two gluons with momenta $k_1$ and $k_2$ gives $k_{1\mu}\mathcal M^{\mu\nu} \propto k_2^\nu$, which vanishes only if the second gluon is physical. A remainder with two unphysical gluons survives. The ghost loop, with its factor $-1$, subtracts it.

The counting is visible for $g = 0$. Integrating over $n$ real commuting fields with the operator $\partial^2 = \partial^\mu\partial_\mu$ gives $(\det\partial^2)^{-n/2}$. Four components of $A^a_\mu$ give the power $-2$, and the ghosts give $+1$. The product, $(\det\partial^2)^{-1}$, is that of two real fields, the two polarizations.

## Checks

- **Abelian limit.** For $f^{abc} = 0$ the determinant is $\det\partial^2$, a constant independent of $A$. The ghosts are free fields that never touch a photon, and QED in covariant gauges can be computed without them.
- **Dimensions.** The kinetic term requires the mass dimensions of $c$ and $\bar c$ to add up to 2, for example 1 each. The interaction then has $1 + 1 + 1 + 1 = 4$ (one derivative and three fields), with $g$ a pure number.
- **Toy model.** The two-dimensional integral gives $\pi$ for both conditions, the value obtained without fixing anything.

## Common mistakes and limits

- **Treating ghosts as particles that escape detection.** They are a way of writing a determinant, and they depend on the gauge chosen. In an axial gauge, $n^\mu A^a_\mu = 0$ with $n$ a fixed vector, the determinant is that of $n^\mu\partial_\mu$. It does not contain the field, and the ghosts decouple. The price is a more complicated gluon propagator.
- **Confusing ghosts with timelike gluons.** The states of negative norm in the gluon field exist also in QED. Ghosts are separate fields that compensate for them.
- **Taking $\bar c$ for the complex conjugate of $c$.** In the integral they are independent variables.
- **Forgetting repeated solutions.** The derivation assumed that each orbit meets the condition once, or always the same number of times, and that the determinant has a fixed sign. For the covariant condition in a non-abelian theory this fails for large fields: some orbits meet it several times. These **Gribov copies**, named after Vladimir Gribov, do not affect the expansion in powers of $g$, which explores small fields. They matter for non-perturbative studies in a fixed gauge.

## Connections

The construction completes the quantization of [Yang–Mills theory](yang-mills-theory.md) and generalizes the covariant [quantization of the electromagnetic field](../canonical-quantization/electromagnetic-field-quantization.md). The gauge-fixed Lagrangian is no longer gauge invariant, but it has a remaining global symmetry that mixes $A$ with $c$, the subject of *BRST symmetry*. Ghost loops enter every covariant-gauge calculation of loop corrections in *perturbative QCD*. *Lattice QCD* can avoid them, because on a finite lattice the integral over the group is finite.
