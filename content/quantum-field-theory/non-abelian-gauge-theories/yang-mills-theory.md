---
id: quantum-field-theory/non-abelian-gauge-theories/yang-mills-theory
title: Yang-Mills theory
summary: Gauge theory with a non-commuting symmetry group, whose gauge fields interact with each other.
prerequisites: [quantum-field-theory/quantum-electrodynamics/tree-level-qed-processes]
tags: [quantum-field-theory, gauge-theory, yang-mills, non-abelian, gluons]
aliases: [teoria di Yang-Mills, teorie di gauge non abeliane]
references:
  - title: An introduction to gauge theories and group theory in particle physics
    author: Hao-Lin Li, Hao Sun, Ming-Lei Xiao, Jiang-Hao Yu
    url: https://arxiv.org/abs/2602.01258
    license: CC-BY-4.0
    note: "Yang and Mills (1954) and local isospin; covariant derivative with plus sign, field strength with minus sign before the structure constants, Lagrangian."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The photon carries no electric charge. Two beams of light cross without deflecting each other, apart from tiny effects of virtual electrons. This is a special feature of electromagnetism, tied to the fact that its symmetry consists of multiplying a field by a phase, and phases commute. **Yang–Mills theory** asks what happens if the symmetry consists of matrices, which in general do not commute. The answer is a theory built like electromagnetism but with a new property: its gauge fields carry the charge to which they couple, so they act on each other. Chen Ning Yang and Robert Mills proposed it in 1954 for the isospin symmetry of protons and neutrons. That application did not succeed, but the same structure now describes the strong and the weak interaction.

The picture to keep in mind is an arrow in an internal space attached to each point of spacetime, for example the three colours of a quark. The choice of axes in that space is a convention, and it may be made differently at each point. The gauge field is the instruction for comparing arrows at neighbouring points.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used. The conventions extend those of the page on [tree-level QED](../quantum-electrodynamics/tree-level-qed-processes.md), with $q$ replaced by $gT^a$.

## The group

The matter field $\psi$ is a column of $N$ [Dirac fields](../canonical-quantization/dirac-field.md) of equal mass $m$. A transformation multiplies it by a matrix $U$ of the group [SU($N$)](../../algebra/lie-groups-and-lie-algebras/sun-groups.md), unitary and of determinant 1. Near the identity such matrices are built from $N^2 - 1$ Hermitian traceless **generators** $T^a$, with

$$
[T^a, T^b] = if^{abc}T^c, \qquad \operatorname{Tr}(T^aT^b) = \tfrac12\delta^{ab} .
$$

Repeated group indices are summed. The real numbers $f^{abc}$, antisymmetric in all indices, are the **structure constants**. They vanish for a commuting (**abelian**) group. For SU(2), $T^a = \sigma_a/2$ with the Pauli matrices, and $f^{abc} = \epsilon^{abc}$. For [SU(3)](../../algebra/lie-groups-and-lie-algebras/su3-group.md) there are eight generators.

## Precise statement

There is one vector field $A^a_\mu$ for each generator, collected in the matrix $A_\mu = A^a_\mu T^a$. With a dimensionless coupling $g$, define the **covariant derivative** and the **field strength**

$$
D_\mu = \partial_\mu + igA_\mu, \qquad F^a_{\mu\nu} = \partial_\mu A^a_\nu - \partial_\nu A^a_\mu - gf^{abc}A^b_\mu A^c_\nu .
$$

The Lagrangian density is

$$
\mathcal L = -\tfrac14F^a_{\mu\nu}F^{a\,\mu\nu} + \bar\psi(i\gamma^\mu D_\mu - m)\psi .
$$

It is unchanged by the local transformation with any matrix function $U(x)$,

$$
\psi \to U\psi, \qquad A_\mu \to UA_\mu U^\dagger + \frac ig(\partial_\mu U)U^\dagger .
$$

## Derivation

**The gauge field.** If $U$ depends on $x$, then $\partial_\mu(U\psi) = U\partial_\mu\psi + (\partial_\mu U)\psi$, and the kinetic term is not invariant. We want a derivative with $D'_\mu(U\psi) = U D_\mu\psi$. Inserting $D_\mu = \partial_\mu + igA_\mu$,

$$
(\partial_\mu U)\psi + U\partial_\mu\psi + igA'_\mu U\psi = U\partial_\mu\psi + igUA_\mu\psi .
$$

Hence $igA'_\mu U = igUA_\mu - \partial_\mu U$. Multiplying by $U^\dagger$ on the right and dividing by $ig$ gives the transformation above. For $U = e^{-ig\Lambda^aT^a}$ with small $\Lambda^a$ it becomes

$$
\delta A^a_\mu = \partial_\mu\Lambda^a + gf^{abc}\Lambda^bA^c_\mu .
$$

The first term is that of electromagnetism. The second rotates the gauge fields into one another even when $\Lambda^a$ is constant, which is the sign that they carry charge.

**The field strength.** Two covariant derivatives do not commute:

$$
[D_\mu, D_\nu]\psi = ig\left(\partial_\mu A_\nu - \partial_\nu A_\mu + ig[A_\mu, A_\nu]\right)\psi = igF_{\mu\nu}\psi .
$$

The terms with derivatives of $\psi$ cancel, so $F_{\mu\nu}$ is a matrix and not an operator. Its components follow from $ig[A_\mu, A_\nu] = ig\,A^b_\mu A^c_\nu\,if^{bca}T^a = -gf^{abc}A^b_\mu A^c_\nu T^a$. Since $D_\mu \to UD_\mu U^\dagger$, also $F_{\mu\nu} \to UF_{\mu\nu}U^\dagger$. The field strength is therefore not invariant, unlike in electromagnetism, but the trace of its square is:

$$
-\tfrac12\operatorname{Tr}(F_{\mu\nu}F^{\mu\nu}) = -\tfrac14F^a_{\mu\nu}F^{a\,\mu\nu} .
$$

A mass term $\frac12M^2A^a_\mu A^{a\,\mu}$ would change under $\delta A \propto \partial\Lambda$, so it is not allowed.

**Interactions.** Write $F^a = (\partial A)^a - gfAA$ and square it. Besides the kinetic term one finds

$$
\mathcal L_3 = gf^{abc}(\partial_\mu A^a_\nu)A^{b\,\mu}A^{c\,\nu}, \qquad \mathcal L_4 = -\tfrac14g^2f^{abc}f^{ade}A^b_\mu A^c_\nu A^{d\,\mu}A^{e\,\nu} .
$$

These are vertices with three and four gauge fields. The matter vertex is $-ig\gamma^\mu T^a$. All three contain the same $g$, because all come from the same derivative.

![Left: the three vertices of the theory; matter with one gauge field, strength g; three gauge fields, strength g; four gauge fields, strength g squared; the last two exist only in a non-abelian theory. Right: angle by which an SU(2) doublet is rotated after a trip around a square, against the squared product of coupling, potential and side; the exact curve, solid, starts along the small-square law, dashed; with one generator, dotted line, there is no rotation](../../../figures/quantum-field-theory/non-abelian-gauge-theories/yang-mills-vertices-and-loop.svg)

**Field equations.** Varying $A^a_\nu$ gives

$$
\partial_\mu F^{a\,\mu\nu} - gf^{abc}A^b_\mu F^{c\,\mu\nu} = g\,\bar\psi\gamma^\nu T^a\psi .
$$

The term with $f^{abc}$ can be moved to the right, where it acts as a current of the gauge field itself. Without matter the equations are still nonlinear.

## Why the self-interaction is needed

The page on tree-level QED showed that the two Compton diagrams cancel when the polarization $\epsilon_\nu$ of the incoming photon is replaced by its momentum $k_\nu$. The first leaves $\bar u'\gamma^\mu u$, and the second the same with a minus sign. In the present theory the incoming field has index $b$ and the outgoing one index $a$. The first diagram contains $T^aT^b$ and the second $T^bT^a$, so what remains is proportional to

$$
\bar u'\gamma^\mu\,(T^aT^b - T^bT^a)\,u = if^{abc}\,\bar u'\gamma^\mu T^cu \ne 0 .
$$

A third diagram is needed, in which the matter line emits one gauge field that joins the two external ones. With the vertex $\mathcal L_3$ and a physical polarization of the outgoing field, it cancels the remainder. This works only if the coupling in $\mathcal L_3$ equals that of matter.

## Worked example: a field from constant potentials

In electromagnetism constant potentials produce no field. Take SU(2) with the constant potentials $A^1_x = A^2_y = a$, components $\mu = 1$ and $2$ with lower index, all others zero. The derivatives vanish, but

$$
F^3_{12} = -gf^{312}A^1_1A^2_2 = -ga^2 .
$$

The generators 1 and 2 have produced a magnetic field along generator 3. For $\alpha_s = g^2/4\pi = 0.118$, the strong coupling at the mass of the $Z$ boson, $g = 1.22$. With $a = 1.00\unit{GeV}$ the field is $1.22\unit{GeV^2}$ in magnitude, and its energy density is

$$
\tfrac12(F^3_{12})^2 = 0.741\unit{GeV^4} = \frac{0.741}{(0.19733)^3}\unit{GeV/fm^3} = 96.5\unit{GeV/fm^3} .
$$

**Seeing it as a rotation.** Carry a doublet around a square of side $s$ in the $xy$ plane. Each side multiplies it by $e^{\mp igasT}$, with $T^1$ or $T^2$. The product of the four matrices is a rotation in the internal space by an angle $\theta$ with $\cos(\theta/2) = 1 - 2\sin^4(gas/2)$. For $gas = 0.500$ this gives $\theta = 0.245\unit{rad}$. For small squares $\theta \to (gas)^2 = g\,|F^3_{12}|\,s^2$, here $0.250$: the field strength is the rotation per unit area, divided by $g$. If both potentials point along the same generator, the four matrices cancel and $\theta = 0$.

## Checks

- **Dimensions.** $A$ has mass dimension 1 and $g$ is a number, so $\partial A$ and $gAA$ both have dimension 2. Every term of $\mathcal L$ has dimension 4.
- **Abelian limit.** With $f^{abc} = 0$ and one generator equal to a number $q/g$, all formulas become those of QED.
- **Weak coupling.** For $g \to 0$ there remain $N^2 - 1$ free fields like that of light, each with two polarizations: three for SU(2), eight for SU(3).
- **Numerical test.** For a random SU(2) field and a random $U(x)$, the transformed potential reproduces $UFU^\dagger$, and $F^a_{\mu\nu}F^{a\,\mu\nu}$ does not change.

## Common mistakes and limits

- **Choosing a different $g$ for each multiplet.** In electromagnetism each particle can have its own charge. Here the commutator fixes the scale of the generators, so every multiplet couples with the same $g$. A second factor in the group may have a second coupling.
- **Taking $F^a_{\mu\nu}$ for an observable.** It rotates under gauge transformations. Only combinations such as $F^aF^a$ are invariant.
- **Losing signs.** With $D_\mu = \partial_\mu - igA_\mu$, also common, the sign before $gf^{abc}$ in $F$ is plus.
- **Concluding that the force has long range.** Massless classical fields suggest it. In the quantum theory of the strong interaction the coupling grows with distance and coloured particles are confined, while the weak bosons get their masses from the *Higgs mechanism*. A mathematical proof that the pure theory has a lowest excitation of nonzero mass is still missing.
- **Quantizing it like QED.** In covariant gauges the loops need the additional *Faddeev–Popov ghosts*.

## Connections

The theory generalizes the coupling used in [QED](../quantum-electrodynamics/tree-level-qed-processes.md). Its geometry, with $A$ as a connection and $F$ as a curvature, is on the page on [fiber bundles and gauge connections](../../geometry/differential-geometry/fiber-bundles-and-gauge-connections.md), which uses anti-Hermitian matrices, $igA_\mu$ in the present notation. With SU(3) it becomes *perturbative QCD*, where the self-interaction leads to *asymptotic freedom*. In the electroweak theory it is combined with the *Higgs mechanism*.
