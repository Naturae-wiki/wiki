---
id: mechanics/gravitation-and-central-forces/three-body-problem
title: Three-body problem and Lagrange points
summary: "The motion of three gravitating bodies is generally not solvable in closed form, but in the circular restricted problem five equilibrium points, the Lagrange points, exist."
prerequisites: [mechanics/gravitation-and-central-forces/two-body-problem]
tags: [gravitation, three-body, lagrange-points]
aliases: [problema dei tre corpi]
references:
  - title: "Three-body problem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Three-body_problem"
    license: "CC-BY-SA-4.0"
    note: "Euler 1767, Lagrange 1772, non-existence of further analytic integrals (Poincaré), Sundman's series of 1912, the 3-4-5 problem and the escape of its lightest body."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Two stars bound by gravity trace neat ellipses for ever, and a formula gives their orbits. Add a third and the neatness is gone. The three swoop past one another, pair up, change partners, and often one is thrown out for good. The law of force is still Newton's, as simple as before. What is lost is any general formula that can be used to look far ahead. This is the **three-body problem**. It is worth knowing for three reasons: it shows where the exact solutions of mechanics end, it was where deterministic chaos was first glimpsed, and its special cases describe moons, asteroids and spacecraft.

## The equations, and why the two-body trick fails

Three point bodies of masses $m_1, m_2, m_3$ (in $\mathrm{kg}$) have positions $\vec r_i$ (in $\mathrm{m}$) in an inertial frame. Each is attracted by the other two:

$$
\ddot{\vec r}_i = \sum_{j\neq i}\frac{Gm_j\,(\vec r_j - \vec r_i)}{|\vec r_j - \vec r_i|^3}, \qquad i = 1, 2, 3 ,
$$

with $G = 6.674\times10^{-11}\unit{N\,m^2/kg^2}$. In the [two-body problem](two-body-problem.md) the force depends on the single vector $\vec r_1 - \vec r_2$, so the relative motion separates and becomes that of one body in a central field. Here the acceleration of body 1 relative to body 2 also contains the pull of body 3 on each, which depends on where body 3 is. The equations do not separate.

**Counting.** Nine coordinates and nine velocities make a state of $18$ numbers. The general laws supply ten conserved quantities: total momentum ($3$), the uniform motion of the centre of mass ($3$), angular momentum ($3$) and energy ($1$). For two bodies the same ten constrain $12$ numbers, and the [Runge–Lenz vector](runge-lenz-vector.md) provides one more independent quantity, so that just the position along the orbit is left. For three bodies too much freedom remains. In work published around 1890 Poincaré showed that, when two of the masses are small compared with the third, no further independent conserved quantity exists that is a single-valued analytic function of the state and of the small masses.

This does not mean that solutions do not exist. In 1912 Karl Sundman found a convergent series valid for all times whenever the angular momentum is not zero. It converges so slowly that it is useless for computing, and orbits are found by numerical integration.

## An exact solution: the turning triangle

Some special motions can be written down. Euler found in 1767 solutions in which the three bodies stay on a turning straight line. In 1772 Lagrange found a more surprising one: three bodies of *any* masses at the corners of an equilateral triangle that turns rigidly.

The proof is short. Put the origin at the centre of mass, so $\sum_jm_j\vec r_j = 0$, let every side have length $d$, and call $M$ the total mass. All the distances in the equations are $d$. The term with $j = i$ would be zero, so it can be included in the sum:

$$
\ddot{\vec r}_i = \frac G{d^3}\sum_jm_j(\vec r_j - \vec r_i) = \frac G{d^3}\left(0 - M\vec r_i\right) = -\frac{GM}{d^3}\,\vec r_i .
$$

Each body is accelerated towards the centre of mass in proportion to its distance from it. That is the acceleration $-\omega^2\vec r_i$ of a uniform rotation at the angular velocity

$$
\omega = \sqrt{\frac{G(m_1 + m_2 + m_3)}{d^3}} ,
$$

the same for all three, so if they start with that rotation the triangle keeps its shape. Each body describes its own circle, as on the left of the figure.

**Worked example.** Three stars of one solar mass, with $GM_\odot = 1.327\times10^{20}\unit{m^3/s^2}$, stand at the corners of a triangle of side $d = 1.496\times10^{11}\unit{m}$, the distance from the Earth to the Sun. Then $\omega = \sqrt{3(1.327\times10^{20})/(1.496\times10^{11})^3} = 3.45\times10^{-7}\unit{rad/s}$, and the period is $2\pi/\omega = 211$ days, or one year divided by $\sqrt3$. Each star is $d/\sqrt3 = 8.64\times10^{10}\unit{m}$ from the centre and moves at $29.8\unit{km/s}$.

**Existing is not lasting.** This solution is exact, but for three equal stars the slightest disturbance grows. For circular motion the triangle is stable only if one body dominates, when $(m_1 + m_2 + m_3)^2 > 27\,(m_1m_2 + m_2m_3 + m_3m_1)$. Three equal masses give $9$ against $81$.

![Left: Lagrange's solution for masses 1, 2 and 3. The bodies, drawn at the corners of an equilateral triangle, circle about the common centre of mass (cross) at the same angular velocity; the dashed triangle shows them 75 degrees later. Right: bodies of mass 3, 4 and 5 released from rest at the corners of a 3-4-5 triangle, in units with $G = 1$. The curves give the distance between the positions of the lightest body in two runs started 0.001 (dashed) or 0.000001 (solid) apart. After the close encounters the difference grows roughly exponentially until the two runs have nothing in common.](../../../figures/mechanics/gravitation-and-central-forces/three-body-triangle-and-chaos.svg)

## Sensitivity to the start

The right side of the figure shows the typical case. Masses $3$, $4$ and $5$ are released from rest at the corners of a right triangle with sides $3$, $4$ and $5$, each opposite the mass of the same number. In the reference run they pass close to one another many times, until after time $60$ the lightest is thrown out and the other two depart as a pair.

Now move the lightest body by $0.001$ at the start. For about $30$ time units nothing much happens. Then each close passage magnifies the difference, and by time $44$ the two runs disagree by more than one unit of length. At time $70$ the shifted system has not broken up. Making the initial shift a *thousand times smaller* delays the disagreement only to about time $58$. Every factor of ten in precision buys roughly the same short extension of the forecast. This is the mark of chaos, measured by [Lyapunov exponents](../nonlinear-dynamics-and-chaos/lyapunov-exponents.md).

## The circular restricted problem

A useful simplification makes the third body so light that it does not disturb the others: an asteroid with the Sun and Jupiter, or a probe with the Earth and the Moon. The masses $M_1 > M_2$ move on circles at a distance $d$, with $\omega^2 = G(M_1 + M_2)/d^3$.

In the [rotating frame](../kinematics/rotating-reference-frames.md) that follows them, both are at rest. The light body feels their gravity, the centrifugal force and the [Coriolis force](../kinematics/coriolis-force.md). With $\vec v$ its velocity in this frame,

$$
\dot{\vec v} = -\nabla U_\text{eff} - 2\vec\omega\times\vec v, \qquad U_\text{eff} = -\frac{GM_1}{r_1} - \frac{GM_2}{r_2} - \tfrac12\omega^2\rho^2 ,
$$

where $U_\text{eff}$, in $\mathrm{J/kg}$, is the effective potential, $r_1$ and $r_2$ are the distances from the two masses, and $\rho$ is the distance from the axis of rotation. Take the scalar product with $\vec v$. The Coriolis term is perpendicular to $\vec v$ and drops out, leaving $\frac{\dd}{\dd t}\left(\tfrac12v^2\right) = -\frac{\dd U_\text{eff}}{\dd t}$. So

$$
E_\text{J} = \tfrac12v^2 + U_\text{eff}
$$

is conserved. (The *Jacobi constant* is usually defined as $-2E_\text{J}$.) Since $v^2 \ge 0$, the body can never enter a region where $U_\text{eff} > E_\text{J}$. One conserved quantity does not give the orbit, but it can prove that a probe with too little energy cannot get from the Earth to the Moon.

The body can rest in the rotating frame where $\nabla U_\text{eff} = 0$. There are five such places, the [Lagrange points](lagrange-points.md): $L_1$, $L_2$ and $L_3$ on the line of the two masses, which are Euler's solutions with one tiny mass, and $L_4$ and $L_5$, which complete Lagrange's equilateral triangles. For $M_2 \ll M_1$, $L_1$ and $L_2$ lie at about $d\,(M_2/3M_1)^{1/3}$ from the smaller mass, $1.5\times10^6\unit{km}$ for the Earth and the Sun. The first three are unstable. The triangular ones are stable to small disturbances if $M_1/M_2 > 24.96$, which is what the condition above becomes when $m_3 \to 0$.

## Checks and common mistakes

- **Limit of two bodies.** With $m_3 \to 0$ the formula for $\omega$ becomes $\sqrt{G(m_1 + m_2)/d^3}$, Kepler's third law for a circular orbit.
- **Dimensions.** $GM/d^3$ is in $\mathrm{(m^3/s^2)/m^3} = \mathrm{s^{-2}}$, as $\omega^2$ must be.
- **"Unsolvable" does not mean unpredictable at all.** Numerical integration works very well for a limited time. How long depends on the system.
- **Chaos is not randomness.** The equations are deterministic. It is our knowledge of the start that is limited.
- **"Three bodies are always chaotic."** Orderly arrangements abound: a close pair with a distant third, like the Earth and Moon going round the Sun, can keep its structure for billions of years.
- **Energy in the restricted problem.** The ordinary energy of the light body is not conserved, because the big masses move. This is what lets a probe gain speed by flying past a planet.

## Limits and connections

The bodies are treated as points and the gravity as Newtonian. Real encounters may end in collisions, tides or relativistic effects. The page builds on the [two-body problem](two-body-problem.md) and prepares for the [Lagrange points](lagrange-points.md). How order survives small disturbances is the subject of the [KAM theorem](../integrable-systems-and-perturbations/kam-theorem.md), and how it breaks down that of [Hamiltonian chaos](../nonlinear-dynamics-and-chaos/hamiltonian-chaos.md).
