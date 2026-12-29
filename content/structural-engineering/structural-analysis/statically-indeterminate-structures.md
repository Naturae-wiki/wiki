---
id: structural-engineering/structural-analysis/statically-indeterminate-structures
title: "Statically indeterminate structures"
summary: "Structures with more supports than equilibrium can resolve, solved by adding compatibility of displacements."
prerequisites: [structural-engineering/structural-analysis/trusses, structural-engineering/strength-of-materials/beam-deflections]
tags: [structural-analysis, compatibility, force-method, continuous-beams]
aliases: [strutture iperstatiche, metodo delle forze, equazioni di congruenza]
references:
  - title: "Statically indeterminate"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Statically_indeterminate"
    license: "CC-BY-SA-4.0"
    note: "Definition by insufficient equilibrium equations, three-support beam with four reactions, need for material properties and compatibility, and the link with states of self-stress."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A stool with three legs stands firmly on any floor, and equilibrium tells how much each leg carries. Add a fourth leg and the question has no answer from forces alone. If one leg is slightly short, it may carry nothing; if it is slightly long, it carries too much. The shares depend on how stiff the legs are and how well they fit. Structures of this kind are called **statically indeterminate**. They are common, because extra supports make a structure stiffer and give the load more than one path. To solve them we must add to the balance of forces a statement about geometry: after deformation the parts must still fit together.

## Counting the unknowns

A body in the plane has three equations of [static equilibrium](../../mechanics/angular-momentum/static-equilibrium.md). A beam on one pin and two rollers has four reaction components, so one is left undetermined. The number of unknowns in excess of the independent equilibrium equations is the **degree of static indeterminacy** $s$. For a plane [truss](trusses.md) with $m$ bars, $r$ reactions and $n$ joints, held firmly in place,

$$
s = m + r - 2n .
$$

Here is another way to see it. Remove supports or bars, or cut members, until the structure is determinate but still stable. The number of removed forces is $s$. They are called **redundants**, and what is left is the **primary structure**. The choice is not unique, but $s$ is.

Three sets of equations always solve the problem:

1. **equilibrium** of forces and moments;
2. the **material law**, linking forces to deformations;
3. **compatibility**: the deformed parts fit each other and the supports.

In a determinate structure the first set is enough for the forces. In an indeterminate one all three must be solved together, which is why the stiffnesses $EI$ and $EA$ appear in the forces.

## The force method

Take the redundants $X_1, \dots, X_s$ as unknowns, and apply them to the primary structure as if they were loads. Let $\delta_{i0}$ be the displacement that the real loads cause at the place and in the direction of $X_i$, and $f_{ij}$ the displacement there caused by $X_j = 1$. For a linear elastic structure superposition holds, so the total displacement is

$$
\delta_{i0} + \sum_{j=1}^{s} f_{ij}X_j = \Delta_i , \qquad i = 1, \dots, s .
$$

The right side is the displacement that really occurs: zero for a rigid support, or a known settlement. Displacements are in $\mathrm{m}$, forces in $\mathrm{N}$ and flexibilities $f_{ij}$ in $\mathrm{m/N}$. The coefficients come from standard [beam deflections](../strength-of-materials/beam-deflections.md) or from [energy methods](../strength-of-materials/energy-methods-for-structures.md), which also show that $f_{ij} = f_{ji}$. There are as many equations as unknowns. Once the redundants are known, everything else follows from equilibrium.

## Worked example: a beam on three supports

A steel beam runs over two equal spans $L = 6\unit{m}$ with supports A, B and C at one level. It carries $w = 18\unit{kN/m}$ and has $EI = 17.1\unit{MN\,m^2}$, the same section as the floor beam in the page on deflections. The bending moment $M$ is positive when the beam sags. Here $s = 1$.

**Primary structure.** Remove B. A simple beam of span $2L$ remains.

**Displacement due to the load**, at B, positive downward:

$$
\delta_{B0} = \frac{5w(2L)^4}{384EI} = \frac{5wL^4}{24EI} = 0.284\unit{m} .
$$

**Displacement due to the reaction** $R_B$, upward at midspan:

$$
f_{BB}R_B = \frac{R_B(2L)^3}{48EI} = \frac{R_BL^3}{6EI} .
$$

**Compatibility.** The support does not move, so $\delta_{B0} - f_{BB}R_B = 0$ and

$$
R_B = \frac{5wL^4}{24EI}\cdot\frac{6EI}{L^3} = \frac54wL = 135\unit{kN} .
$$

**Equilibrium.** The total load is $2wL = 216\unit{kN}$, so $R_A = R_C = \tfrac12(216 - 135) = 40.5\unit{kN} = \tfrac38wL$. The moment at B is

$$
M_B = R_AL - \frac{wL^2}{2} = \left(\tfrac38 - \tfrac12\right)wL^2 = -\frac{wL^2}{8} = -81\unit{kN\,m} .
$$

In the span, the shear $R_A - wx$ vanishes at $x = \tfrac38L = 2.25\unit{m}$, where $M = R_A^2/(2w) = \tfrac{9}{128}wL^2 = 45.6\unit{kN\,m}$.

![Top: the beam, with the redundant support B drawn hollow. Middle: the moment of the load on the primary beam, the moment of the reaction alone, and their sum. Bottom: the final moment with level supports and with B lowered by 10 mm. Sagging moments are plotted downward.](../../../figures/structural-engineering/structural-analysis/two-span-beam-force-method.svg)

Compare with two separate simple beams of $6\unit{m}$. Each would have $M = wL^2/8 = 81\unit{kN\,m}$ at midspan. Continuity has not lowered the largest moment; it has moved it to the support and changed its sign. The gain is in stiffness. The largest sag falls from $5wL^4/(384EI) = 17.8\unit{mm}$ to $wL^4/(185EI) = 7.4\unit{mm}$. The central support pays for this: $135\unit{kN}$ instead of $108$.

## Settlement, temperature and fit

Let the support B sink by $\Delta = 10\unit{mm}$. Compatibility becomes $\delta_{B0} - f_{BB}R_B = \Delta$, so

$$
\Delta R_B = -\frac{6EI\Delta}{L^3} = -4.75\unit{kN}, \qquad
\Delta M_B = \frac{3EI\Delta}{L^2} = +14.3\unit{kN\,m} .
$$

The hogging moment at B falls to $66.7\unit{kN\,m}$ and the largest sagging moment rises to $51.1\unit{kN\,m}$. If A and C sank instead, by the same amount, the moment at B would grow to $-95.3\unit{kN\,m}$. The extra moment is proportional to $EI$: a stiffer beam suffers *more* from a given settlement.

This is a general feature. In a determinate structure a small settlement, a uniform temperature change or a bar made slightly too long just moves the parts, without stress. In an indeterminate one they can produce **self-stress**, a set of internal forces in equilibrium with no external load.

## Checks

**Dimensions.** $EI\Delta/L^3$ has units $\mathrm{N\,m^2\cdot m/m^3} = \mathrm{N}$, a force.

**Limiting cases.** Suppose the middle support is a spring of stiffness $k$, which sinks by $R_B/k$. Compatibility gives

$$
R_B = \frac{\delta_{B0}}{f_{BB} + 1/k} .
$$

If $k \to \infty$ this returns $\tfrac54wL$. If $k \to 0$ it gives $R_B = 0$, the simple beam of span $2L$. The beam itself resists at B with stiffness $1/f_{BB} = 475\unit{kN/m}$, and a support is "rigid" when $k$ is much larger than that. With $k = 5000\unit{kN/m}$, $R_B = 123\unit{kN}$, already $9\%$ less. **Load follows stiffness.**

**Another route.** By symmetry the beam does not rotate at B, so each span is a cantilever fixed at B and propped at the other end. The page on beam deflections finds the prop reaction $\tfrac38wL$ for that case, in agreement with $R_A$.

## Common mistakes and limits

- **Removing the wrong restraint.** The primary structure must be stable. If all the horizontal restraint of the beam is released, a mechanism is left.
- **Mixing sign conventions.** Displacements at $X_i$ are positive in the direction chosen for $X_i$. Above, the upward effect of $R_B$ was subtracted from a downward displacement; either way works if it is kept throughout.
- **Counting without looking.** $s \ge 0$ does not prove stability. Three parallel rollers give three reactions, but the beam can still slide.
- **Forgetting that sizes come first.** The forces depend on $EI$, so the sections must be guessed, the structure solved, and the sections revised.
- **Trusting elastic forces up to collapse.** Beyond yield the moments redistribute. In a ductile structure this usually helps, as shown in [plastic analysis](plastic-analysis-of-structures.md).

Is redundancy good? It offers alternative load paths and smaller deflections, at the cost of sensitivity to settlement and temperature. A determinate structure ignores settlement, but the loss of one member can turn it into a mechanism.

The force method is instructive by hand, but the choice of redundants is awkward to automate. The [direct stiffness method](direct-stiffness-method.md) takes the joint displacements as unknowns instead, and treats determinate and indeterminate structures alike.
