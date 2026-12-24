---
id: mechanics/newtonian-dynamics/forces-in-mechanics
title: Weight, friction, elastic and viscous forces
summary: "Force laws used throughout mechanics: weight near the Earth, static and kinetic friction, Hooke's law for springs, and drag proportional to velocity or its square."
prerequisites: [mechanics/newtonian-dynamics/newtons-laws]
tags: [dynamics, friction, springs, drag]
aliases: ["forza peso, forza d'attrito, forza elastica e forza viscosa", forze in meccanica]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Newton's second law, $\vec F = m\vec a$, says what a force does to a body of mass $m$. It does not say what the force is. To predict a motion you need a second kind of information: a **force law**, a rule that gives the force from the circumstances, such as how far a spring is stretched or how fast a ball moves through the air. A handful of force laws covers most of everyday mechanics. The picture to keep in mind is a set of four graphs, one per force, each plotted against a different variable: a constant, a sloping line, a step and a curve. This page puts them side by side and shows how to combine them. Each has a page of its own with the details.

## Two kinds of force

Before using [Newton's laws](newtons-laws.md) it helps to sort the forces on a body.

- **Forces given by a law.** If you know the position and velocity of the body, you can calculate them: weight, spring force, drag, kinetic friction once the normal force is known.
- **Constraint forces.** The [normal force](normal-force.md) $N$ of a surface, the [tension](tension.md) of an inextensible string and static friction have no such formula. They take whatever value is needed to prevent a motion: sinking into the table, stretching, sliding. They come out of the equations as results.

Most mistakes in mechanics problems come from treating the second kind as if it were the first, for instance by writing $N = mg$ without checking.

![Four force laws, each against the variable it depends on; a positive force points in the positive direction. Weight does not change with height near the ground. The spring force is a straight line of negative slope. Dry friction jumps from one constant value to the opposite one when the sliding reverses, and at zero velocity can take any value between the static limits. Drag is zero at rest and grows with speed, linearly (dashed) or quadratically (solid).](../../../figures/mechanics/newtonian-dynamics/force-laws-at-a-glance.svg)

## Weight: a constant

Near the surface of the Earth a body of mass $m$, in kilograms, is pulled down by its [weight](weight.md)

$$
\vec W = m\vec g ,
$$

in newtons, with $g \approx 9.81\unit{m/s^2}$. It does not depend on the velocity, and hardly on the height as long as that is small compared with the radius of the Earth. If weight is the only force, $m\vec a = m\vec g$ gives $\vec a = \vec g$ for every body. The mass cancels because the mass that gravity pulls on is proportional to the mass that resists acceleration, a fact examined under [inertial and gravitational mass](inertial-and-gravitational-mass.md).

## Springs: proportional to displacement

A spring stretched by $x$, in metres, from its natural length pulls back with

$$
F = -kx ,
$$

where $k$, in $\mathrm{N/m}$, is the spring constant and the minus sign says that the force is opposite to the displacement. This is [Hooke's law](spring-force.md), good for small deformations. With $k = 200\unit{N/m}$ and $x = 0.05\unit{m}$ the pull is $10\unit{N}$. Alone on a mass, this force gives $m\ddot x = -kx$, whose solutions are oscillations of angular frequency $\sqrt{k/m}$: the [harmonic oscillator](../oscillations/harmonic-oscillator.md).

## Dry friction: a threshold, then a constant

Where two dry surfaces touch, friction acts along the contact and opposes the *relative* sliding of the surfaces, or prevents it from starting. With $N$ the size of the normal force:

- **[Static friction](static-friction.md)**: $f_\text{s} \le \mu_\text{s}N$. As long as nothing slides, the force has the value and the direction that equilibrium demands, up to this maximum.
- **[Kinetic friction](kinetic-friction.md)**: $f_\text{k} = \mu_\text{k}N$ during sliding, nearly independent of the speed.

The coefficients $\mu_\text{s}$ and $\mu_\text{k}$ are pure numbers that depend on the pair of surfaces, and usually $\mu_\text{k} \le \mu_\text{s}$. In this approximate model the area of contact does not enter.

On a slope of angle $\theta$ the normal force is $N = mg\cos\theta$ and gravity pulls along the slope with $mg\sin\theta$. A block at rest is about to slide when $mg\sin\theta = \mu_\text{s}mg\cos\theta$, that is $\tan\theta = \mu_\text{s}$. For $\mu_\text{s} = 0.4$ this is $21.8^\circ$, whatever the mass.

## Drag: growing with speed

A fluid resists a body moving through it with a [drag force](drag-forces.md) opposite to the velocity $\vec v$ relative to the fluid. Two limits are simple:

$$
\vec F = -b\vec v \quad\text{(slow, small, viscous)}, \qquad \vec F = -c\,|\vec v|\,\vec v \quad\text{(fast, large)},
$$

with $b$ in $\mathrm{kg/s}$ and $c$ in $\mathrm{kg/m}$. Unlike dry friction, drag vanishes at zero speed, so however small a steady push, it sets a floating boat in motion.

Because drag grows with speed, a falling body stops accelerating when drag balances weight. With linear drag and downward velocity $v$, $m\dot v = mg - bv$. Setting $\dot v = 0$ gives the [terminal velocity](terminal-velocity.md) $v_\text{t} = mg/b$. The difference $u = v_\text{t} - v$ obeys $\dot u = -(b/m)u$, so it dies away exponentially, and starting from rest

$$
v(t) = v_\text{t}\left(1 - \mathrm{e}^{-t/t_\text{r}}\right), \qquad t_\text{r} = \frac mb .
$$

**Checks.** $mg/b$ is in $\mathrm{N/(kg/s)} = \mathrm{m/s}$. For $t \ll t_\text{r}$, $1 - \mathrm{e}^{-t/t_\text{r}} \approx t/t_\text{r}$ and $v \approx gt$, free fall. With quadratic drag the balance $mg = cv^2$ gives $v_\text{t} = \sqrt{mg/c}$ instead.

## Worked example: spring, slope and friction together

A block of $2.0\unit{kg}$ rests on a $30^\circ$ slope, held by a spring of $k = 200\unit{N/m}$ attached higher up and parallel to the slope. The coefficients are $\mu_\text{s} = 0.40$ and $\mu_\text{k} = 0.30$. For which extensions $x$ does the block stay at rest?

**The forces.** Perpendicular to the slope nothing accelerates, so $N = mg\cos30^\circ = 17.0\unit{N}$. Along it, weight pulls down with $mg\sin30^\circ = 9.81\unit{N}$ and the spring up with $kx$. Friction can supply up to $\mu_\text{s}N = 6.80\unit{N}$ either way.

**The range.** If the spring pulls weakly, friction helps it, pointing *up* the slope: rest requires $kx \ge 9.81 - 6.80 = 3.01\unit{N}$. If it pulls strongly, friction points *down*: $kx \le 9.81 + 6.80 = 16.61\unit{N}$. The block stays anywhere between

$$
x = \frac{3.01}{200} = 1.5\unit{cm} \quad\text{and}\quad x = \frac{16.61}{200} = 8.3\unit{cm} .
$$

At $x = 9.81/200 = 4.9\unit{cm}$ the friction is zero. Without friction this would be the only position of rest; with it there is a whole interval, and the friction at each point follows from equilibrium, not from $\mu_\text{s}N$.

**Outside the range.** Released at $x = 12\unit{cm}$, the block feels $24.0\unit{N}$ up the slope and starts to slide up. Kinetic friction, $\mu_\text{k}N = 5.10\unit{N}$, points down, and

$$
a = \frac{24.0 - 9.81 - 5.10}{2.0} = 4.5\unit{m/s^2} .
$$

This is the value at the start only: as the spring shortens, its force falls.

## Common mistakes

- **Setting static friction equal to $\mu_\text{s}N$.** That is its maximum, reached at the point of slipping.
- **Setting $N = mg$ by habit.** On a slope, in an elevator, or with a slanted pull, it is something else.
- **"Friction opposes motion."** It opposes relative sliding. The friction that a truck bed exerts on a crate pushes the crate forward as the truck speeds up.
- **Adding a "force of motion".** A sliding body needs no force to keep moving. Every force in the diagram must have a source: the Earth, a surface, a spring, a fluid.
- **Using a law outside its range.** Springs yield, $g$ falls with altitude, and drag is often in between the two simple limits.

## Connections

This page builds on [Newton's laws](newtons-laws.md). The tool for combining forces is the [free-body diagram](free-body-diagrams.md), and the classic exercise is the [inclined plane](inclined-plane.md). All the contact forces here are large-scale effects of the forces between atoms, which are electric in origin and governed by quantum mechanics. Weight, by contrast, is the close-up form of [universal gravitation](../gravitation-and-central-forces/universal-gravitation.md). Which of these forces have a potential energy is the subject of [conservative forces](../work-and-energy/conservative-forces.md): weight and springs do, friction and drag do not.
