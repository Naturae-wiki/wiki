---
id: mechanics/angular-momentum/static-equilibrium
title: "Static equilibrium"
summary: "The two conditions for equilibrium of an extended body: zero net force and zero net torque."
prerequisites: [mechanics/angular-momentum/torque, mechanics/newtonian-dynamics/free-body-diagrams]
tags: [dynamics, statics, torque, equilibrium]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 4, section \"Applications to statics\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Simple Machines: The Lever\"."
aliases: [equilibrio statico, statica del corpo rigido]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A bridge, a parked crane and a ladder against a wall have something in common: many forces act on them and nothing moves. For a point particle it is enough that the forces add up to zero. An extended body needs more. Push with equal and opposite forces on the two ends of a ruler, sideways, and the forces cancel but the ruler spins. **Static equilibrium** therefore asks for two balances at once, one of forces and one of torques, and together they are strong enough to find the forces that hold a structure up.

## The two conditions

A rigid body at rest in an inertial frame stays at rest if and only if

$$
\sum_i\vec F_i = \vec 0, \qquad \sum_i\vec\tau_{O,i} = \vec 0 .
$$

Here $\vec F_i$ are the *external* forces on the body, in newtons, and $\vec\tau_{O,i} = \vec r_i\times\vec F_i$ is the [torque](torque.md) of each about a point $O$, in $\mathrm{N\,m}$. The internal forces are left out because they cancel in pairs.

The first condition keeps the center of mass from accelerating. The second, by the [angular momentum theorem for systems](angular-momentum-of-a-system.md), keeps the angular momentum constant, so a rigid body that is not turning does not start to turn. The words *at rest* matter: a body that satisfies both conditions may also be moving at constant velocity or spinning steadily about a symmetry axis.

If all the forces lie in the $xy$ plane, the conditions reduce to three equations: $\sum F_x = 0$, $\sum F_y = 0$ and $\sum\tau_z = 0$. At most three unknowns can be found from them.

## Any point will do

Torques depend on the point they are taken about, so it seems that the second condition should be checked for every $O$. It is enough to check one. About a point $O'$ displaced by $\vec d$, every position becomes $\vec r_i - \vec d$, and

$$
\sum_i(\vec r_i - \vec d)\times\vec F_i = \sum_i\vec r_i\times\vec F_i - \vec d\times\sum_i\vec F_i .
$$

When the forces balance, the last term is zero and the total torque is the same about both points. This freedom is the main tool of statics. **Take torques about a point where unknown forces act**: they have no lever arm there and drop out of the equation.

A procedure that works for most problems:

1. Draw a [free-body diagram](../newtonian-dynamics/free-body-diagrams.md), with every external force at its point of application and the weight at the [center of gravity](center-of-gravity.md).
2. Write the force balance in components.
3. Write the torque balance about a well-chosen point.
4. Solve, then check that the result is physically possible: a floor cannot pull, a rope cannot push, and static friction has a maximum.

## Example: a ladder against a wall

A uniform ladder of length $\ell$ and weight $W$ leans on a frictionless wall at angle $\theta$ with the floor. Four forces act on it: the weight at its middle, the normal force $N_1$ and the friction $f$ of the floor at the foot, and the horizontal push $N_2$ of the wall at the top.

![A ladder leaning against a frictionless wall. The floor exerts the normal force $N_1$ and the friction $f$ at the foot, the wall pushes horizontally with $N_2$ at the top, and the weight $W$ acts at the middle.](../../../figures/mechanics/angular-momentum/ladder.svg)

The force balance gives $N_1 = W$ vertically and $f = N_2$ horizontally. For the torques the foot is the best point, since two of the unknowns act there. The lever arm of $N_2$ is the height of the top, $\ell\sin\theta$, and that of $W$ is half the horizontal extent, $\frac{\ell}{2}\cos\theta$. The two torques have opposite signs, so

$$
N_2\,\ell\sin\theta = W\,\tfrac{\ell}{2}\cos\theta \quad\Rightarrow\quad f = N_2 = \frac{W}{2\tan\theta}.
$$

[Static friction](../newtonian-dynamics/static-friction.md) can supply this only if $f \le \mu_\text{s}N_1$, where $\mu_\text{s}$ is the friction coefficient of the floor, a pure number. The ladder stands if

$$
\tan\theta \ge \frac{1}{2\mu_\text{s}} .
$$

With $\mu_\text{s} = 0.40$ the limit is $\theta = 51.3^\circ$. Neither the weight nor the length matters.

**Limits.** For an upright ladder, $\theta\to90^\circ$, the friction needed goes to zero. For a nearly flat one, $\theta\to0$, it grows without bound, so no real floor will do.

## Climbing the ladder

Now a person of mass $M = 75\unit{kg}$ climbs a ladder of mass $m = 12\unit{kg}$ and has covered a fraction $s$ of its length. The new weight $Mg$ acts at horizontal distance $s\,\ell\cos\theta$ from the foot. The balance becomes

$$
N_1 = (m + M)\,g, \qquad N_2\,\ell\sin\theta = \left(\tfrac12 m + sM\right)g\,\ell\cos\theta .
$$

With $f = N_2$, the friction coefficient needed at the foot is

$$
\mu_\text{needed} = \frac{f}{N_1} = \frac{\frac12 m + sM}{(m + M)\tan\theta}.
$$

For $M = 0$ this returns the earlier result $1/(2\tan\theta)$. At $\theta = 75^\circ$ with the person three quarters of the way up, $N_1 = 87\times9.81 = 853\unit{N}$ and $f = N_2 = 62.25\times9.81/\tan75^\circ = 164\unit{N}$, so $\mu_\text{needed} = 0.19$: safe on a floor with $\mu_\text{s} = 0.40$.

At $60^\circ$ the story is different. The formula reaches $0.40$ at

$$
s = \frac{0.40\times87\times\tan60^\circ - 6}{75} = 0.72 .
$$

The ladder holds when the person starts to climb and slips when they are almost three quarters of the way up, as the figure shows. A ladder that feels secure on the bottom rungs has not been tested yet.

![Friction coefficient needed at the foot of a 12 kg ladder against the fraction $s$ of its length climbed by a 75 kg person, for three angles with the floor. The need rises steadily with height. At 60 degrees it passes the available value 0.40 at $s = 0.72$ and the ladder slips; at 70 and 75 degrees it stays below.](../../../figures/mechanics/angular-momentum/ladder-required-friction.svg)

## When statics is not enough

Suppose the wall has friction too. A vertical friction force at the top is a fourth unknown, and there are still only three equations. The problem is **statically indeterminate**: many sets of forces satisfy both conditions, and rigid-body statics cannot choose among them. The same happens with a table on four legs. There are three useful equations, one for vertical forces and two for torques about horizontal axes, and four unknown forces.

Real bodies do pick one answer, because nothing is perfectly rigid. The tiny deformations of legs and floor decide how the load is shared, and finding them belongs to the theory of elasticity. With three legs the count is right and the load on each is fixed by statics. Three feet also always lie in one plane, which is why a three-legged stool does not wobble on an uneven floor and a four-legged one often does.

## Common mistakes

- **Leaving out a force at the pivot.** Its torque vanishes about the pivot, but it still belongs in the force balance.
- **Setting $f = \mu_\text{s}N$ from the start.** Friction takes the value that equilibrium requires; $\mu_\text{s}N$ is only its maximum, reached when the body is about to slip.
- **Counting torque equations about several points as new information.** In a plane, no choice of points gives more than three independent equations.
- **Confusing equilibrium with stability.** The conditions say that the body can stay where it is, not that it returns after a small push. That is the subject of [stability of equilibrium](../work-and-energy/stability-of-equilibrium.md).

## Connections

The page builds on [torque](torque.md) and on free-body diagrams. Balanced torques also explain the lever and other [simple machines](../work-and-energy/simple-machines.md). The same equilibrium conditions can be derived from work instead of forces, through the [principle of virtual work](../lagrangian-mechanics/virtual-work-principle.md), which leaves out the reactions of ideal constraints altogether.
