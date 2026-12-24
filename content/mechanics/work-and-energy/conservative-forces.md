---
id: mechanics/work-and-energy/conservative-forces
title: "Conservative forces"
summary: "Forces whose work is path-independent, equivalently zero around every closed path or with zero curl."
prerequisites: [mechanics/work-and-energy/work-of-a-variable-force]
tags: [dynamics, energy, conservative-forces]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Sections \"Work and Potential Energy\" and \"Positive and negative work\"."
aliases: [forze conservative]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Carry a book from the floor to a shelf. You can lift it straight up, or wander around the room and climb a ladder; gravity does the same work on the book either way. Now drag a heavy box across the floor between two corners, first directly and then by a long detour: friction does more work on the longer route. Gravity is a **conservative** force, one whose work depends only on where the motion starts and ends. Friction is not. The distinction matters because only for conservative forces can work be stored and fully recovered, and only for them does a potential energy exist.

## Definition

Let $\vec F(\vec r)$ be a force, in newtons, that depends only on the position $\vec r$ of the body on which it acts. The force is **conservative** if its work, in joules,

$$
W_{A\to B} = \int_A^B\vec F\cdot\dd\vec r ,
$$

is the same for every path from $A$ to $B$, for every pair of points in the region considered. The integral is the [work of a variable force](work-of-a-variable-force.md). The force must be a fixed function of position. If it also changed with time, or with the velocity, the work would depend on when and how fast the path was travelled and not only on its shape.

![For a conservative force the work from $A$ to $B$ is the same along every path; equivalently, the work around any closed loop is zero.](../../../figures/mechanics/work-and-energy/path-independence.svg)

## Four equivalent statements

For a continuously differentiable force field, these say the same thing:

1. The work from $A$ to $B$ is the same along every path.
2. The work around every closed path is zero: $\oint\vec F\cdot\dd\vec r = 0$.
3. There is a scalar function $U(\vec r)$, the [potential energy](potential-energy.md), such that $\vec F = -\nabla U$.
4. The [curl](../../geometry/vector-and-tensor-calculus/curl.md) of the force vanishes, $\nabla\times\vec F = \vec 0$, in a region without holes (*simply connected*: every loop can be shrunk to a point inside it).

**1 and 2 are equivalent.** Reversing a path changes the sign of its work, because every $\dd\vec r$ changes sign. Go from $A$ to $B$ along path $1$ and return along path $2$: the loop has work $W_1 - W_2$. It is zero exactly when $W_1 = W_2$.

**1 implies 3.** Fix a reference point $O$ and define $U(\vec r) = -\int_O^{\vec r}\vec F\cdot\dd\vec r$. This is a proper function of position only because the path does not matter. Extend the path by a short step $\Delta x$ along the $x$-axis: $U$ changes by $-F_x\,\Delta x$ to first order, so $\partial U/\partial x = -F_x$. The same argument holds for $y$ and $z$, and together they say $\vec F = -\nabla U$.

**3 implies 1.** Along a path $\vec r(t)$, the chain rule gives $\nabla U\cdot\dot{\vec r} = \dd U/\dd t$, so

$$
W_{A\to B} = -\int\nabla U\cdot\dot{\vec r}\,\dd t = -\int\frac{\dd U}{\dd t}\,\dd t = U(A) - U(B) ,
$$

which contains only the end points.

**3 implies 4.** The $z$ component of the curl is $\partial F_y/\partial x - \partial F_x/\partial y = -\partial^2U/\partial x\,\partial y + \partial^2U/\partial y\,\partial x = 0$, because mixed second derivatives are equal. The other components work in the same way.

**4 implies 2.** In a region without holes, every closed path is the edge of some surface, and [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md) turns the work around the path into the flux of the curl through that surface, which is zero.

In practice the fourth statement is the quickest test, and the third is what one uses afterwards.

## Worked example: two fields, two routes

Compare two forces in the plane that differ by a single sign, with $k = 1\unit{N/m}$:

$$
\vec F = k\,(y,\,x), \qquad \vec G = k\,(-y,\,x) .
$$

Move from $A = (0, 0)$ to $B = (2, 3)$, in metres, along two routes: first along $x$ and then up, or first up and then along $x$.

![The same two routes from A to B in two force fields. Left, F = k(y, x): both routes give +6 J. Right, G = k(−y, x), which circulates around the origin: the first route gives +6 J and the second −6 J. Arrows show the direction and relative size of the force.](../../../figures/mechanics/work-and-energy/two-fields-two-paths.svg)

For $\vec F$, route 1 has $F_x = ky = 0$ on the first leg, then $F_y = kx = 2\unit{N}$ over $3\unit{m}$: the work is $6\unit{J}$. Route 2 has $F_y = 0$ on the first leg, then $F_x = 3\unit{N}$ over $2\unit{m}$: again $6\unit{J}$. The curl is $k - k = 0$, and $U = -kxy$ is a potential energy: $-\nabla U = k(y, x)$, and $U(A) - U(B) = 6\unit{J}$.

For $\vec G$, route 1 again gives $+6\unit{J}$, but on the last leg of route 2 the force is $-3\unit{N}$ over $2\unit{m}$, so the work is $-6\unit{J}$. **Check with the curl:** it equals $k - (-k) = 2k = 2\unit{N/m}$. Going out along route 1 and back along route 2 gives $6 - (-6) = 12\unit{J}$, which is the curl times the enclosed area, $2\cdot6\unit{m^2}$, as Stokes' theorem requires. A body carried around this loop again and again would gain energy at every turn; no function of position could keep that account.

## Which forces are conservative

- **Uniform gravity.** With $y$ upwards, $\vec F = -mg\,\uJ$ and the work is $-mg(y_B - y_A)$ for any path.
- **Central forces that depend only on distance.** Let $\vec F = f(r)\,\vers{r}$. Differentiating $r^2 = \vec r\cdot\vec r$ gives $r\,\dd r = \vec r\cdot\dd\vec r$, that is $\vers{r}\cdot\dd\vec r = \dd r$. Hence $W = \int_{r_A}^{r_B}f(r)\,\dd r$, which depends only on the two distances. This covers [universal gravitation](../gravitation-and-central-forces/universal-gravitation.md), the electrostatic force of a point charge, and an ideal [spring](../newtonian-dynamics/spring-force.md) fixed at one end.
- **Any force along a line that depends only on $x$.** In one dimension $U(x) = -\int F\,\dd x$ always exists.
- **Sums of conservative forces**, since their potential energies add.

## Which forces are not

[Kinetic friction](../newtonian-dynamics/kinetic-friction.md) on a fixed surface points against the velocity, so every piece of the path adds negative work. Drag a $10\unit{kg}$ box, with friction coefficient $0.30$, around a rectangle of $2\unit{m}$ by $3\unit{m}$: the friction force is $0.30\cdot10\cdot9.81 = 29\unit{N}$, the perimeter $10\unit{m}$, and the work around the closed path $-294\unit{J}$, not zero. [Drag](../newtonian-dynamics/drag-forces.md) in a fluid at rest behaves in the same way.

A third group is easy to misplace. The magnetic force and, in a rotating frame, the [Coriolis force](../kinematics/coriolis-force.md) depend on velocity, so they are not of the form $-\nabla U(\vec r)$. But they are always perpendicular to the velocity and do no work at all, so they never spoil the conservation of energy.

## Common mistakes

- **"Not conservative means dissipative."** The force $\vec G$ above is a pure function of position and can feed energy in as well as take it out.
- **"Zero curl is always enough."** Holes matter. The force $c\,(-y, x)/(x^2 + y^2)$ has zero curl everywhere except at the origin, where it is undefined, yet its work around a circle centred there is $2\pi c$.
- **Testing one loop.** Zero work around one closed path proves nothing. The condition is about all of them.
- **"Energy is not conserved with friction."** Total energy is. What fails is the bookkeeping with a potential energy: the missing part has become internal energy.

## Connections

This page builds on the work of a variable force. It is what makes [potential energy](potential-energy.md) possible, and through it the [conservation of mechanical energy](conservation-of-mechanical-energy.md). Recovering the force from $U$ is the subject of [force from potential energy](force-and-potential-energy.md), and the balance with friction is in [work of non-conservative forces](work-of-non-conservative-forces.md).
