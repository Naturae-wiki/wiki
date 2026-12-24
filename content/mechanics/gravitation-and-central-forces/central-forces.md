---
id: mechanics/gravitation-and-central-forces/central-forces
title: "Central forces"
summary: "Forces directed along the line to a fixed centre: conservation of angular momentum and planar motion."
prerequisites: [mechanics/angular-momentum/conservation-of-angular-momentum]
tags: [dynamics, central-forces, angular-momentum]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 4, section \"Application to planetary motion\"."
  - title: "Bertrand's theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bertrand%27s_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement of the theorem (inverse square and harmonic oscillator only), author and date."
aliases: [forze centrali]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Swing a ball on a string around your hand. The string can only pull along its own length, so it can pull the ball inwards but can never push it forwards or backwards around the circle. Every **central force** has this limitation: it always points along the line joining the body to one fixed point, the *centre*. Gravity from a star that hardly moves, the electric force from a heavy nucleus and a spring anchored at one end all behave this way. The limitation is what makes them tractable. A force that can never twist the body about the centre leaves its angular momentum alone, and from that single fact follow a flat orbit, a law of areas and the reduction of the problem to one dimension.

## Definition

Put the origin at the centre. Let $\vec r$ be the position of the body, $r = |\vec r|$ its distance in metres and $\vers{r} = \vec r/r$ the unit vector pointing outwards. In this page a central force has the form

$$
\vec F = f(r)\,\vers{r},
$$

where $f(r)$, in newtons, is negative for an attraction and positive for a repulsion. Two properties are packed in here. The *direction* is always along $\vers r$; and the *strength* depends on the distance alone, not on the angle, the velocity or the time. The first gives conservation of angular momentum, the second conservation of energy. Some authors call a force central when only the first holds.

| Force | $f(r)$ |
|---|---|
| Gravity of a fixed mass $M$ on a mass $m$ | $-GMm/r^2$ |
| Electric force between charges $q_1$, $q_2$, one fixed | $q_1q_2/(4\pi\varepsilon_0r^2)$ |
| Ideal spring of zero natural length, constant $k$ | $-kr$ |

## Angular momentum: a flat orbit and equal areas

The [angular momentum](../angular-momentum/conservation-of-angular-momentum.md) about the centre is $\vec L = m\,\vec r\times\vec v$, for a body of mass $m$ and velocity $\vec v$. Differentiate it:

$$
\frac{\dd\vec L}{\dd t} = m\,\vec v\times\vec v + \vec r\times m\vec a = \vec 0 + \vec r\times\vec F = r f(r)\,\vers r\times\vers r = \vec 0 .
$$

Both cross products vanish because they contain parallel vectors. So $\vec L$ is constant in size and in direction.

**The motion is planar.** By construction $\vec r$ is perpendicular to $\vec L$ at every instant. Since $\vec L$ does not move, $\vec r$ stays for ever in the plane through the centre perpendicular to it. That plane is fixed by the initial position and velocity. If $\vec L = \vec 0$, the velocity points along $\vec r$ and the motion is on a straight line through the centre.

**Equal areas in equal times.** With [polar coordinates](../kinematics/kinematics-in-polar-coordinates.md) $(r, \theta)$ in the plane, only the transverse velocity $r\dot\theta$ contributes, and $L = mr^2\dot\theta$. In a time $\dd t$ the line from the centre sweeps a thin triangle of base $r$ and height $r\dot\theta\,\dd t$, so

$$
\frac{\dd A}{\dd t} = \tfrac12r^2\dot\theta = \frac{L}{2m} = \text{const}.
$$

This is the second of [Kepler's laws](keplers-laws.md), but nothing in the argument mentioned gravity. The figure shows it at work for three different forces.

![Three orbits launched from the same point (dot) with the same sideways velocity (arrow), under attractive forces of equal strength at the start but different dependence on distance. All are planar, and in each panel the two shaded sectors are swept in equal times and have equal areas. Only the first and third close after one turn.](../../../figures/mechanics/gravitation-and-central-forces/central-force-orbits.svg)

## Energy

In a small displacement $\dd\vec r$ the work of the force is $f(r)\,\vers r\cdot\dd\vec r$. The product $\vers r\cdot\dd\vec r$ is the change $\dd r$ of the distance, because moving sideways does not alter $r$. The work from one point to another is therefore $\int_{r_1}^{r_2}f(r)\,\dd r$, whatever the path between them: the force is [conservative](../work-and-energy/conservative-forces.md), with potential energy

$$
U(r) = -\int f(r)\,\dd r, \qquad f(r) = -\frac{\dd U}{\dd r}.
$$

The speed has a radial part $\dot r$ and a transverse part $r\dot\theta = L/(mr)$, so the conserved energy is

$$
E = \tfrac12m\left(\dot r^2 + r^2\dot\theta^2\right) + U(r) = \tfrac12m\dot r^2 + \frac{L^2}{2mr^2} + U(r).
$$

The angle has disappeared. What is left is a one-dimensional problem for $r(t)$ in the [effective potential](effective-potential.md) $U(r) + L^2/(2mr^2)$; once it is solved, $\dot\theta = L/(mr^2)$ gives the angle. Eliminating the time instead gives the shape of the path directly, through the [orbit equation](orbit-equation.md).

**Dimensions.** $L^2/(mr^2)$ has $([M][L]^2[T]^{-1})^2/([M][L]^2) = [M][L]^2[T]^{-2}$, an energy.

## Worked example: how close does it come?

A puck of mass $m = 0.50\unit{kg}$ slides without friction on a table, pulled towards a fixed point by a spring force $f = -kr$ with $k = 8.0\unit{N/m}$. At distance $0.60\unit{m}$ it moves at $1.0\unit{m/s}$ perpendicular to the spring. The two conserved quantities are

$$
L = mrv = 0.30\unit{kg\,m^2/s}, \qquad E = \tfrac12mv^2 + \tfrac12kr^2 = 0.25 + 1.44 = 1.69\unit{J}.
$$

At the nearest and farthest points $\dot r = 0$, so $E = L^2/(2mr^2) + \tfrac12kr^2$. Writing $s = r^2$, in SI units, and multiplying by $s$,

$$
4.0\,s^2 - 1.69\,s + 0.090 = 0 \quad\Rightarrow\quad s = 0.36\ \text{or}\ 0.0625,
$$

that is $r = 0.60\unit{m}$, the start, and $r = 0.25\unit{m}$. The speed at the nearest point is $L/(mr) = 2.4\unit{m/s}$.

**Check.** For this force the Cartesian components separate into two harmonic oscillations of angular frequency $\omega = \sqrt{k/m} = 4.0\unit{rad/s}$. Starting from the end of one axis with speed $v$, the other semi-axis is $v/\omega = 0.25\unit{m}$. The orbit is an ellipse with the *middle* at the centre of force, as in the right-hand panel.

## Which orbits close?

A bounded orbit swings between a smallest and a largest distance. Whether it retraces itself depends on the angle turned during one swing. For most force laws that angle is not, in general, a rational fraction of a full turn, and the orbit is a rosette that never closes, like the middle panel. **Bertrand's theorem** (1873) says that among all central forces with potential $U(r)$ only two make *every* bounded orbit close: the attractive inverse square and Hooke's law. Closure is thus a sensitive test. A slow turning of a planet's ellipse reveals either the pull of other planets or a departure from the pure inverse square, and a small unexplained part of Mercury's turning was one of the first successes of general relativity.

## Common mistakes and limits

- **"Constant angular momentum means constant speed."** In the example the speed goes from $1.0$ to $2.4\unit{m/s}$ while $L$ stays at $0.30$.
- **Taking $\vec L$ about another point.** The torque vanishes only about the centre of force.
- **Forgetting the word "fixed".** A real star moves too. Two bodies acting on each other along their joining line reduce to this page through the [two-body problem](two-body-problem.md) and the [reduced mass](reduced-mass.md).
- **Assuming that central implies conservative.** Pull a puck in by hand, through a hole in the table: the string force is along $\vers r$, so $L$ is conserved, but its strength is chosen by your hand and not by $r$, and the energy changes. Taking $0.20\unit{kg}$ from a circle of $0.50\unit{m}$ at $2.0\unit{m/s}$ to one of $0.25\unit{m}$ doubles the speed and costs $1.2\unit{J}$ of work.
- **Magnetic and drag forces** depend on the velocity and are not central in the sense used here.

## Connections

The page rests on [conservation of angular momentum](../angular-momentum/conservation-of-angular-momentum.md). In the language of [symmetries](../lagrangian-mechanics/symmetries-and-conservation-laws.md), $\vec L$ is conserved because the force looks the same from every direction. The same reduction opens the way to planetary [orbits](orbits.md) and to [Rutherford scattering](rutherford-scattering.md), where the force is repulsive.
