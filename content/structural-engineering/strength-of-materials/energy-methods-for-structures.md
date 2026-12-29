---
id: structural-engineering/strength-of-materials/energy-methods-for-structures
title: "Energy methods for structures"
summary: "Strain energy, Castigliano's theorem and the unit-load method for the deflection of beams and trusses."
prerequisites: [mechanics/lagrangian-mechanics/virtual-work-principle, structural-engineering/strength-of-materials/beam-deflections]
tags: [strength-of-materials, strain-energy, deflection, virtual-work]
aliases: [teorema di Castigliano, metodo della forza unitaria, energia di deformazione]
references:
  - title: "Castigliano's method"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Castigliano%27s_method"
    license: "CC-BY-SA-4.0"
    note: "Statements of the two theorems: linear elasticity is needed for the second; for a nonlinear force-displacement curve the complementary energy replaces the strain energy."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A truss with thirteen bars sags under its load. The bars have changed length by different amounts, and the joints have moved to fit. Finding how far one joint has dropped by following the geometry from bar to bar is tedious. Energy gives a shortcut. The loads do work as the structure deforms, and in an elastic structure this work is stored in the stretched and bent members, like the energy of a spring. By asking how the stored energy depends on one load, or by letting one small imaginary load do work, we obtain the displacement at one chosen point from a single sum over the members.

## Strain energy

Pull slowly on a linear elastic bar of length $L$ and axial rigidity $EA$. The force grows from zero to $N$ in proportion to the elongation $\delta = NL/(EA)$ found for [bars under axial load](axial-loading.md), so the work done is the area of a triangle:

$$
U = \tfrac12 N\delta = \frac{N^2L}{2EA} .
$$

This is the **strain energy**, in joules. For bending, take a slice of beam of length $\dd x$ under a moment $M$. Its two faces turn relative to each other by $\dd\theta = \dd x/R = M\,\dd x/(EI)$, as in [beam deflections](beam-deflections.md). The moment grows in proportion to the angle, so the slice stores $\tfrac12M\,\dd\theta$. Adding slices and members gives

$$
U = \sum_\text{bars}\frac{N^2L}{2EA} + \sum_\text{beams}\int\frac{M^2}{2EI}\,\dd x .
$$

Shear and torsion add similar terms. In slender beams the shear term is usually small.

Energy already solves one problem. A cantilever of length $L$ with a load $P$ at the tip has $|M| = Px$, with $x$ measured from the tip, so $U = P^2L^3/(6EI)$. The load did the work $\tfrac12Pv$. Equating the two gives $v = PL^3/(3EI)$, the standard result. But this trick works for a single load, and for the displacement of that load in its own direction. The next two results remove both restrictions.

## Castigliano's theorem

Let loads $P_1, P_2, \dots$ act on a linear elastic structure whose supports do not move, and let $\delta_i$ be the displacement of the point of application of $P_i$, measured along $P_i$. By superposition

$$
\delta_i = \sum_j f_{ij}P_j ,
$$

where the flexibility coefficient $f_{ij}$, in $\mathrm{m/N}$, is the displacement at $i$ caused by a unit load at $j$.

**The coefficients are symmetric.** Apply $P_1$ slowly, then $P_2$. During the second step $P_1$ is already present at full value and moves by $f_{12}P_2$, without a factor $\tfrac12$. The total work is $\tfrac12f_{11}P_1^2 + \tfrac12f_{22}P_2^2 + f_{12}P_1P_2$. In the opposite order the last term is $f_{21}P_1P_2$. The final state is the same, so the stored energy is the same, and $f_{12} = f_{21}$. This is Maxwell's reciprocal theorem.

**The theorem.** When all the loads grow together, $U = \tfrac12\sum_i P_i\delta_i = \tfrac12\sum_{i,j}f_{ij}P_iP_j$. Differentiate with respect to one load $P_k$, which appears once as $P_i$ and once as $P_j$:

$$
\frac{\partial U}{\partial P_k} = \tfrac12\sum_j f_{kj}P_j + \tfrac12\sum_i f_{ik}P_i = \sum_j f_{kj}P_j = \delta_k .
$$

This is Castigliano's second theorem: **the derivative of the strain energy with respect to a load is the displacement of that load along its own direction**. If the "load" is a couple, in $\mathrm{N\,m}$, the derivative is a rotation in radians. The dimensions agree: joules per newton are metres.

Where no load acts, add a fictitious load $F$, differentiate, and then set $F = 0$. For a cantilever with a uniform load $w$, put $F$ at the tip. Then $|M| = \tfrac12wx^2 + Fx$ and

$$
\delta = \int_0^L\frac{M}{EI}\frac{\partial M}{\partial F}\,\dd x\,\bigg|_{F=0} = \int_0^L\frac{wx^2}{2EI}\,x\,\dd x = \frac{wL^4}{8EI} ,
$$

which agrees with double integration. Differentiating *before* integrating, as here, saves work.

## The unit-load method

In the last formula, $\partial M/\partial F$ is just the moment produced by $F = 1$ acting alone. This suggests a more general derivation, from the [principle of virtual work](../../mechanics/lagrangian-mechanics/virtual-work-principle.md).

Remove the real loads and place a unit force at the point and in the direction of interest. It produces bar forces $n$ and moments $m$ in equilibrium with it. Now use the real, small deformation of the structure as the virtual displacement of this second system. The work of the external unit force must equal the work of the internal forces on the real deformations:

$$
1\cdot\delta = \sum_\text{bars}n\,\Delta L + \sum_\text{beams}\int m\,\frac{\dd\theta}{\dd x}\,\dd x .
$$

No material law has been used, so $\Delta L$ may come from any cause: load, temperature or a bar cut too long. For linear elastic members carrying the real forces $N$ and $M$,

$$
\delta = \sum_\text{bars}\frac{N\,n\,L}{EA} + \sum_\text{beams}\int\frac{M\,m}{EI}\,\dd x .
$$

There is no factor $\tfrac12$, because the unit load is at full value while the real deformation takes place. A positive result means motion along the unit load.

## Worked example: sag of a truss

Take the four-panel [truss](../structural-analysis/trusses.md) with panels of $3\unit{m}$, height $4\unit{m}$ and $40\unit{kN}$ at each of B, C and D. Its bar forces $N$ are known from that page. Let every bar be steel with $A = 1000\unit{mm^2}$ and $E = 210\unit{GPa}$, so $EA = 210\unit{MN}$. How far does the middle joint C drop?

Put a downward unit load at C. Each support carries $\tfrac12$. Joint A then gives $n_{AF} = -\tfrac12\cdot\tfrac54 = -0.625$ and $n_{AB} = 0.375$. Joint B, without its own load, gives $n_{BF} = 0$. Moments about C give $n_{FG} = -\tfrac12\cdot\tfrac64 = -0.75$, and the vertical balance of the section gives $n_{FC} = 0.625$. The other half is symmetric.

| Bars | number | $L$ (m) | $N$ (kN) | $n$ | $\sum NnL$ (kN m) |
|---|---|---|---|---|---|
| bottom chord | 4 | 3 | $+45$ | $+0.375$ | 202.5 |
| top chord | 2 | 3 | $-60$ | $-0.75$ | 270.0 |
| end diagonals | 2 | 5 | $-75$ | $-0.625$ | 468.75 |
| inner diagonals | 2 | 5 | $+25$ | $+0.625$ | 156.25 |
| verticals BF, DH | 2 | 4 | $+40$ | $0$ | 0 |
| vertical CG | 1 | 4 | $0$ | $0$ | 0 |

$$
\delta_C = \frac{1097.5\unit{kN\,m}}{210\,000\unit{kN}} = 5.23\times10^{-3}\unit{m} = 5.23\unit{mm} .
$$

![Left: for a stiffening elastic bar the strain energy $U$ is the area under the load-displacement curve and the complementary energy $U^*$ is the area above it; they are equal when the curve is a straight line. Right: how much each group of bars adds to the deflection of joint C in the example. Hatched bars are in compression.](../../../figures/structural-engineering/strength-of-materials/energy-and-unit-load.svg)

The table does more than give a number. The end diagonals cause $43\%$ of the sag, so stiffening them is the most effective remedy. The bars BF and DH do stretch, but this does not move C at all.

**Temperature.** With no load, let the sun warm the top chord alone by $30\unit{K}$. Each of its bars would lengthen by $\Delta L = \alpha L\,\Delta T = 12\times10^{-6}\times3000\times30 = 1.08\unit{mm}$. Then $\delta_C = 2(-0.75)(1.08) = -1.62\unit{mm}$: the joint rises. No bar force appears, because this truss is statically determinate.

## Common mistakes and limits

- **Mixing the two force systems.** $N$ comes from the real loads alone and $n$ from the unit load alone. The support conditions are the same for both.
- **Dropping signs.** $N$ and $n$ are both positive in tension. A product of two compressions is positive.
- **Differentiating with respect to a repeated symbol.** If two loads are both called $P$, $\partial U/\partial P$ gives the *sum* of their displacements. Give them different names, and equate them at the end.
- **Using $\partial U/\partial P = \delta$ for nonlinear material.** With a curved load-displacement graph, the derivative of the complementary energy $U^* = \int\delta\,\dd P$ gives the displacement. For a straight line the two areas are equal.
- **Forgetting large displacements.** The members are assumed to act in their original positions. A slender column close to buckling violates this, and superposition fails.

Setting a derivative to zero is useful too. If a redundant reaction acts at a support that does not move, then $\partial U/\partial R = 0$ is precisely the missing equation for [statically indeterminate structures](../structural-analysis/statically-indeterminate-structures.md). The same energy, written as a function of displacements instead of loads, leads to the [direct stiffness method](../structural-analysis/direct-stiffness-method.md) and, for continuous bodies, to [finite element methods](../../numerical-analysis/differential-equations/finite-element-methods.md).
