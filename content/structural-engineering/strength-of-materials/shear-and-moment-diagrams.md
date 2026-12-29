---
id: structural-engineering/strength-of-materials/shear-and-moment-diagrams
title: "Shear force and bending moment diagrams"
summary: "Internal forces along a beam from equilibrium, the relations between load, shear and moment, and where a beam breaks."
prerequisites: [mechanics/angular-momentum/static-equilibrium]
tags: [beams, shear-force, bending-moment, internal-forces]
aliases: [diagrammi delle sollecitazioni, diagramma del taglio e del momento flettente]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Shear and moment diagram"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Shear_and_moment_diagram
    license: CC-BY-SA-4.0
    note: "Checked: slope of the shear diagram equals the load in magnitude, slope of the moment diagram equals the shear, and the sign convention (sagging moment positive)."
---

Saw through a loaded shelf and the two halves fall. Before the cut, therefore, the material at that place was holding them together, by pushing and pulling across the section. A beam can be strong enough at one section and too weak at another, so its designer needs to know what each section carries. The answer is drawn as two graphs along the beam: the **shear force diagram**, which shows how strongly one side tries to slide past the other, and the **bending moment diagram**, which shows how strongly the load tries to bend the beam there. For many beams both follow from equilibrium alone.

## Internal forces at a section

Take a straight horizontal beam with vertical loads, and let $x$ be the distance from its left end, in metres. Imagine a cut at $x$ and keep the left part. It was at rest, so it must still satisfy the conditions of [static equilibrium](../../mechanics/angular-momentum/static-equilibrium.md) once the action of the removed part is replaced by forces on the cut face. With vertical loads, two quantities are enough:

- the **shear force** $V(x)$, in $\mathrm{N}$, a force parallel to the cut face;
- the **bending moment** $M(x)$, in $\mathrm{N\,m}$, a couple that bends the beam.

If the loads also pull along the beam, there is an axial force $N(x)$ as well, treated in [axial loading](axial-loading.md).

By Newton's third law the two faces of a cut carry opposite forces, so a sign cannot simply mean "up" or "clockwise". The convention used here gives the same sign from either side:

- $V$ is positive when it acts **downward on the left part** (upward on the right part);
- $M$ is positive when it makes the beam **sag**, with the bottom in tension and the top in compression.

Equilibrium of the left part then gives a direct recipe. The shear $V(x)$ is the sum of the upward forces to the left of the cut minus the downward ones. The moment $M(x)$ is the sum of the moments of those same forces about the cut, with upward forces counted as positive, plus any clockwise couple applied there.

## Relations between load, shear and moment

Let $w(x)$ be the distributed load per unit length, in $\mathrm{N/m}$, positive **downward**. Isolate a slice between $x$ and $x + \Delta x$ that carries no point load. On its left face the shear $V$ acts upward, on its right face $V + \Delta V$ acts downward. If $\Delta x$ is small, the load on the slice is $w\,\Delta x$. The vertical forces balance:

$$
V - w\,\Delta x - (V + \Delta V) = 0 \quad\Rightarrow\quad \frac{\Delta V}{\Delta x} = -w .
$$

Now take moments about the right face. The shear $V$ has lever arm $\Delta x$, the load has lever arm about $\Delta x/2$, and the shear on the right face has none:

$$
M + V\,\Delta x - w\,\Delta x\,\frac{\Delta x}{2} - (M + \Delta M) = 0 \quad\Rightarrow\quad \frac{\Delta M}{\Delta x} = V - \frac{w\,\Delta x}{2} .
$$

As $\Delta x \to 0$ the last term vanishes, and

$$
\frac{\dd V}{\dd x} = -w, \qquad \frac{\dd M}{\dd x} = V, \qquad \frac{\dd^2 M}{\dd x^2} = -w .
$$

Integrating the first two between sections $x_1$ and $x_2$ gives the form used when sketching:

$$
V_2 - V_1 = -\int_{x_1}^{x_2} w\,\dd x, \qquad M_2 - M_1 = \int_{x_1}^{x_2} V\,\dd x .
$$

The change in moment is the **area under the shear diagram**. The dimensions agree: a force times a length is a moment.

Concentrated actions make jumps. A downward point load $P$ lowers $V$ by $P$ and gives the moment diagram a corner, because its slope changes suddenly. A couple applied at a point makes $M$ jump and leaves $V$ unchanged. The integral for $V$ must include any point loads between the two sections, and the one for $M$ any applied couples.

## Example: a beam with two loads

A beam of span $L = 6\unit{m}$ rests on a pin at the left end and a roller at the right end. It carries $w = 10\unit{kN/m}$ over its whole length and a point load $P = 12\unit{kN}$ at $a = 2\unit{m}$ from the left.

**Reactions.** The distributed load totals $60\unit{kN}$ and acts at midspan. Moments about the right support give

$$
R_A = \frac{60\times 3 + 12\times 4}{6} = 38\unit{kN}, \qquad R_B = 60 + 12 - 38 = 34\unit{kN} .
$$

**Shear.** Start at $+38\unit{kN}$ and descend by $10\unit{kN}$ per metre. Just left of the point load $V = 38 - 20 = 18\unit{kN}$, and just right of it $V = 18 - 12 = 6\unit{kN}$. The line then crosses zero after another $6/10 = 0.6\unit{m}$, at $x_0 = 2.6\unit{m}$, and reaches $-34\unit{kN}$ at the right end. The reaction $R_B$ brings it back to zero, which checks the arithmetic.

**Moment.** It is zero at the pin, and the areas under the shear diagram give

$$
M(2) = \frac{38 + 18}{2}\times 2 = 56\unit{kN\,m}, \qquad
M(2.6) = 56 + \frac{6\times 0.6}{2} = 57.8\unit{kN\,m} .
$$

From the other side, the area between $x_0$ and the roller is $-\tfrac12\times 34\times 3.4 = -57.8\unit{kN\,m}$, so $M$ returns to zero at the end, as it must at a support that cannot apply a couple.

![Loads, shear force and bending moment for the beam of the example. The shear falls steadily under the uniform load and drops by 12 kN at the point load. The moment has a corner there and is greatest at $x = 2.6$ m, where the shear crosses zero (dashed line).](../../../figures/structural-engineering/strength-of-materials/beam-shear-moment-diagrams.svg)

## Where the beam breaks

Since $\dd M/\dd x = V$, a smooth maximum or minimum of $M$ inside the span lies where $V = 0$. If $V$ changes sign by a jump, at a point load or a support, $M$ has a peak in the form of a corner. The largest $|M|$ must therefore be sought at these sections, at the ends of the beam and on both sides of any applied couple.

This matters because the greatest bending stress at a section is proportional to $|M|$, as shown in [stresses in beams](stresses-in-beams.md). In a beam with the same cross-section everywhere, equally strong in tension and compression, a bending failure is expected to begin where $|M|$ is largest, here $0.6\unit{m}$ from the point load and not under it. Three qualifications apply:

- A material weak in tension, such as unreinforced concrete, cracks on the tension side: the bottom where $M > 0$, the top where $M < 0$.
- If the section varies along the beam, compare the stress at each section, not $M$ alone.
- Short, heavily loaded beams may fail in shear, often near a support, where $|V|$ is largest in this example.

## Checks and common mistakes

**A limiting case.** Suppose the total load, $W = 72\unit{kN}$, were spread evenly. By symmetry each reaction is $W/2$ and the midspan moment is $\tfrac{W}{2}\cdot\tfrac{L}{2} - \tfrac{W}{2}\cdot\tfrac{L}{4} = WL/8 = 54\unit{kN\,m}$. If it were all concentrated at midspan, the second term would vanish and the moment would be $WL/4 = 108\unit{kN\,m}$, twice as much. The value $57.8\unit{kN\,m}$ is a little above the first figure, as expected for a load that is mostly spread out.

Common mistakes:

- **Replacing a distributed load by its resultant before cutting.** This is right for the reactions of the whole beam. For $V(x)$ and $M(x)$, count only the load on the part you keep.
- **Mixing sign conventions.** Some books take $w$ upward or reverse $V$, which changes the signs in the relations. Some structural engineers draw positive $M$ downward, on the tension side. State your choice.
- **Assuming that the moment peaks under the largest load.** Look for the zero of the shear.

**Limits.** The relations are pure equilibrium, so they hold whatever the material, provided the deflections are small enough for the original geometry to be used. Finding the reactions is a separate matter. With more supports than equilibrium can resolve, for example a beam on three supports, stiffness enters too: see [statically indeterminate structures](../structural-analysis/statically-indeterminate-structures.md).

The moment diagram is the starting point for [beam deflections](beam-deflections.md), where $M(x)$ is integrated twice more. It also guides the placing of steel in [reinforced concrete beams](../structural-analysis/reinforced-concrete-beams.md).
