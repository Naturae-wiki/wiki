---
id: structural-engineering/structural-analysis/trusses
title: "Trusses"
summary: "Forces in pin-jointed bars by the methods of joints and sections, zero-force members and determinacy."
prerequisites: [mechanics/angular-momentum/static-equilibrium]
tags: [trusses, statics, method-of-joints, method-of-sections]
aliases: [travature reticolari, strutture reticolari]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Truss"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Truss
    license: CC-BY-SA-4.0
    note: "Checked: loads at joints and pinned ends give pure tension or compression; the count of members, joints and reactions is necessary but not sufficient for stability."
---

Join four bars with hinges into a square and it folds flat at a touch. Join three into a triangle and it keeps its shape, because the angles cannot change unless a bar changes length. A **truss** is a frame built on this fact: straight bars, usually arranged in triangles, that carry loads across a gap by being stretched or squeezed along their length. Roofs, cranes and many bridges use trusses, since a bar pulled or pushed along its axis uses its whole cross-section, while a bent beam works hardest near its top and bottom edges. To design one, we need the force in every bar.

## The ideal truss

The standard model makes three assumptions:

- the bars are straight and joined at their ends by frictionless pins;
- loads and support reactions act at the joints only;
- the weight of each bar is neglected, or divided between its two end joints.

Each bar then feels just two forces, one at each end. By the conditions of [static equilibrium](../../mechanics/angular-momentum/static-equilibrium.md) they must be equal and opposite, so that the forces balance, and must lie along the line joining the two pins, so that the moments balance. A bar of an ideal truss is a **two-force member**: it carries an axial force $N$, in newtons, and no bending.

We take $N > 0$ for **tension** and $N < 0$ for **compression**. A bar in tension pulls on the joints at its ends, towards itself. A bar in compression pushes them away.

## Counting unknowns

Consider a plane truss with $m$ bars, $n$ joints and $r$ reaction components. A pin support gives two components, a roller one. The unknowns are $m + r$. Each joint is a point in equilibrium and supplies two equations, $\sum F_x = 0$ and $\sum F_y = 0$, so there are $2n$ equations.

- If $m + r < 2n$, there are too few bars or supports: the truss is a mechanism and collapses under general loads.
- If $m + r = 2n$ and the bars are well placed, the truss is **statically determinate**: equilibrium fixes every force.
- If $m + r > 2n$, equilibrium cannot fix all the forces, and the stiffness of the bars is needed: see [statically indeterminate structures](statically-indeterminate-structures.md).

The equality is necessary for a stable, determinate truss, but **not sufficient**. A truss can have one panel with two crossed diagonals and another with none. The count may be right while the empty panel folds like the hinged square.

In three dimensions each joint supplies three equations, and $2n$ becomes $3n$.

## Two methods

**Method of joints.** Isolate one joint at a time and write its two force equations. Start where at most two bar forces are unknown, often at a support after finding the reactions, and move on to joints where at most two unknowns remain.

**Method of sections.** Cut the whole truss into two parts and write the equilibrium of one part. A rigid part in the plane has three equations, so a cut through three bars, neither all parallel nor all meeting at one point, can be solved directly. Taking moments about the point where two of the cut bars meet leaves the third as the single unknown. This method reaches a bar in the middle without working through all the joints before it.

Some bars can be recognised at sight as **zero-force members**. At a joint with no external load or reaction:

- if exactly two bars meet and are not in line, both forces are zero;
- if exactly three bars meet and two are in line, the third force is zero.

Both rules come from the force balance perpendicular to one of the bars: just one force has a component in that direction, so it must vanish.

## Example: a four-panel truss

The truss in the figure has four panels $3\unit{m}$ wide and is $4\unit{m}$ high, so each diagonal is $\sqrt{3^2 + 4^2} = 5\unit{m}$ long. It rests on a pin at A and a roller at E, and carries $40\unit{kN}$ at each of the joints B, C and D. It has $m = 13$ bars, $n = 8$ joints and $r = 3$ reactions: $13 + 3 = 2\times 8$, as required.

![Top: bar forces in kN, positive in tension (solid lines) and negative in compression (dashed). The dotted bar CG carries no force. Bottom: the part of the truss to the left of the cut, with the three unknown forces drawn as tensions. The bars FC and BC, extended, meet at C.](../../../figures/structural-engineering/structural-analysis/truss-forces-and-section.svg)

**Reactions.** By symmetry, each support pushes up with $120/2 = 60\unit{kN}$. The horizontal reaction at A is zero.

**Joint A.** Two unknown bars meet here. The diagonal AF rises $4$ for every $5$ along its length:

$$
60 + \tfrac45 N_{AF} = 0 \;\Rightarrow\; N_{AF} = -75\unit{kN}, \qquad
N_{AB} + \tfrac35 N_{AF} = 0 \;\Rightarrow\; N_{AB} = +45\unit{kN} .
$$

**Joint B.** The horizontal balance gives $N_{BC} = N_{AB} = 45\unit{kN}$, and the vertical balance $N_{BF} = 40\unit{kN}$: this bar simply hangs the load at B from the joint F.

**Joint G.** No load acts here and FG and GH are in line, so $N_{CG} = 0$.

**Section through FG, FC and BC.** Keep the left part. Moments about C, where the lines of FC and BC meet, contain the reaction, the load at B and $N_{FG}$, whose lever arm is the height of $4\unit{m}$. Taking clockwise moments as positive,

$$
60\times 6 - 40\times 3 + 4\,N_{FG} = 0 \quad\Rightarrow\quad N_{FG} = -\frac{240}{4} = -60\unit{kN} .
$$

The vertical balance contains one cut bar, because the other two are horizontal:

$$
60 - 40 - \tfrac45 N_{FC} = 0 \quad\Rightarrow\quad N_{FC} = +25\unit{kN} .
$$

**Check.** The horizontal forces on the left part must add to zero: $N_{FG} + \tfrac35 N_{FC} + N_{BC} = -60 + 15 + 45 = 0$. The other half follows by symmetry.

## Reading the result

The numbers have a simple meaning. Imagine a solid beam in place of the truss, with the same span, loads and supports, and draw its [shear force and bending moment](../strength-of-materials/shear-and-moment-diagrams.md). At midspan its moment is $60\times 6 - 40\times 3 = 240\unit{kN\,m}$. The truss supplies this moment through a pair of horizontal forces a height $h$ apart, so the chord force there has magnitude $M/h$, or $240/4 = 60\unit{kN}$. The shear in the second panel, $20\unit{kN}$, is carried by the vertical component of the diagonal, $\tfrac45\times 25 = 20\unit{kN}$. **The chords carry the bending moment and the diagonals carry the shear.**

This also gives a limiting case. For fixed loads and span, the chord force under a given moment varies as $1/h$: a very shallow truss needs enormous chord forces, while a deep one needs small ones but has longer bars, and long bars in compression buckle more easily.

## Common mistakes and limits

- **Removing zero-force members.** A bar with $N = 0$ under one set of loads may work under another. In the example CG also holds the top chord at its middle. Without it, and with the hinge at G, the chord would have no resistance to a small vertical push there.
- **Guessing the sense and then changing signs halfway.** Draw every unknown as a tension. A negative answer means compression, and it goes into the next joint with its sign.
- **Loading a bar between its joints.** The bar then bends and is no longer a two-force member. Treat it as a beam as well.
- **Taking the pins literally.** Many real joints are welded, bolted or riveted and resist rotation. This adds some bending, which is usually secondary when the bars are slender and their axes meet at one point in each joint.
- **Checking strength alone.** Slender bars in compression can fail by [column buckling](../strength-of-materials/column-buckling.md) at a stress far below the strength of the material. A bar carrying $-75\unit{kN}$ may need a stouter section than one carrying $+75\unit{kN}$.

The equations also use the original geometry, so they assume that the joints move very little. To find how far they do move, use [energy methods](../strength-of-materials/energy-methods-for-structures.md). For large or indeterminate trusses, the [direct stiffness method](direct-stiffness-method.md) turns the same joint equations into one linear system for a computer, and [bridges](bridges.md) shows where trusses fit among the other ways to span a gap.
