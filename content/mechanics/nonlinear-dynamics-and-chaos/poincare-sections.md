---
id: mechanics/nonlinear-dynamics-and-chaos/poincare-sections
title: "Poincare sections"
summary: "Reducing a continuous flow to a discrete map by recording crossings of a surface."
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/phase-space]
tags: [chaos, phase-space, maps]
aliases: [sezioni di Poincaré, mappa di Poincaré]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Photograph a carousel once per turn, always at the same instant, and a child sitting still on a horse appears frozen, while one who wanders about traces a pattern of dots. The turning, which you already understand, has vanished from the pictures, and only the interesting part is left. A **Poincaré section** does this for any dynamical system: instead of following a trajectory all the way through [phase space](phase-space.md), it records only the points where the trajectory pierces a chosen surface. A tangle of curves in three dimensions becomes a set of dots on a plane, and a differential equation becomes a map from one dot to the next.

## Construction

Let $\dot{\vec x} = \vec f(\vec x)$ be a flow in an $N$-dimensional phase space. Choose a surface $\Sigma$ of dimension $N-1$ that trajectories cross **transversally**: with $\vers n$ the normal to the surface,

$$
\vec f(\vec x)\cdot\vers n \neq 0 \quad\text{on } \Sigma ,
$$

so that the flow goes through the surface rather than along it. Start at a point $\vec x_k$ of $\Sigma$ and follow the flow until it next crosses $\Sigma$ *in the same direction*. Call that point $\vec x_{k+1}$. The rule

$$
\vec x_{k+1} = P(\vec x_k)
$$

is the **Poincaré map**, or first-return map. It is deterministic, because the flow is, and smooth where the crossing is transversal. It can be inverted by running time backwards. The time between two crossings is in general different for each point. If a trajectory never comes back, $P$ is simply not defined there.

**Periodic driving.** If the equations depend on time with period $T$, time modulo $T$ is one of the phase-space coordinates, and the natural surface is a fixed phase of the drive. The section is then **stroboscopic**: record the state at $t = 0, T, 2T, \dots$. Here every return takes the same time, and transversality is automatic because time always advances.

## Reading a section

| Motion of the flow | Points on the section |
|---|---|
| periodic orbit | one point, or $m$ points visited in turn |
| quasi-periodic orbit on a two-dimensional torus | a closed curve, or several visited in turn, filled little by little |
| chaotic orbit, conservative system | a cloud that spreads over an area |
| chaotic orbit, dissipative system | a fractal set |

A periodic orbit that crosses $\Sigma$ once per cycle is a fixed point of $P$; one that crosses it $m$ times is a fixed point of $P^m$, the map applied $m$ times.

![Stroboscopic Poincaré section of a driven damped pendulum: a periodic motion gives a single point, a chaotic one a fractal set of points.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/poincare-section.svg)

This figure shows the pendulum $\ddot\theta = -\tfrac12\dot\theta - \sin\theta + F\cos(\tfrac23t)$, in units where its small-oscillation frequency is $1$. Drawn as curves, both motions would be hard to interpret. On the section the difference is plain: for $F = 0.9$ the state is the same after every period of the drive, while for $F = 1.15$ the points trace the folded sheets of a [strange attractor](strange-attractors.md).

## Worked example: a map in closed form

For most systems $P$ must be computed numerically. Here is one where every step can be written out. In polar coordinates $(r,\theta)$ take

$$
\dot r = \mu\,r\,(1 - r^2), \qquad \dot\theta = 1 ,
$$

with $\mu>0$ constant and time measured so that one turn lasts $2\pi$. The circle $r = 1$ is a periodic orbit. Choose as section the half-line $\theta = 0$, $r>0$; every trajectory crosses it once per turn, always in the same direction, because $\dot\theta = 1$.

To solve for $r$, set $u = r^{-2}$. Then $\dot u = -2r^{-3}\dot r = -2\mu(r^{-2} - 1) = -2\mu(u - 1)$, so $u - 1$ decays as $e^{-2\mu t}$. After one turn, $t = 2\pi$,

$$
P(r) = \left[1 + \left(\frac1{r^2} - 1\right)e^{-4\pi\mu}\right]^{-1/2} .
$$

![Left: a trajectory of the flow with $\mu = 0.1$ spirals out from r = 0.25 towards the limit cycle (dashed circle); its successive crossings of the section Σ are numbered. Right: the Poincaré map P(r) (thick curve). Going up to the curve and across to the diagonal gives the next crossing, and the staircase climbs to the fixed point r = 1, which is the limit cycle.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/poincare-map-limit-cycle.svg)

**Numbers.** For $\mu = 0.1$ the factor is $e^{-4\pi\mu} = 0.2846$. Starting from $r_0 = 0.25$ the crossings are $0.436$, $0.672$, $0.862$, $0.954$, $0.986$, $0.996$. Near the end the distance from $1$ falls by a factor of about $0.29$ per turn: $0.0459$, $0.0137$, $0.0040$.

A question about a curve in the plane, whether the orbit approaches the circle, has become a question about a function of one variable: does the staircase climb to $r = 1$?

## Stability of periodic orbits

Let $\vec x^*$ be a fixed point of $P$, and start a small distance $\vec\delta_0$ away. To first order $\vec\delta_{k+1} = DP\,\vec\delta_k$, where $DP$ is the matrix of partial derivatives of $P$ at $\vec x^*$. **The periodic orbit is asymptotically stable if every eigenvalue of $DP$ has modulus less than $1$**, and unstable if any has modulus greater than $1$. The eigenvalues, called *Floquet multipliers*, do not depend on which section is used.

In the example, near $r = 1$ we have $r^{-2} - 1\approx-2(r-1)$ on both sides of the map, so $P(r) - 1\approx e^{-4\pi\mu}(r-1)$. The multiplier is $e^{-4\pi\mu} = 0.285$, in agreement with the numbers above. It is less than $1$ for every $\mu>0$ and equals $1$ for $\mu = 0$, when every circle is a periodic orbit and none attracts.

## Hamiltonian systems: the section preserves area

With two degrees of freedom, phase space has four dimensions and the energy surface $H = E$ has three, so a section has two. Record $(y,p_y)$ whenever $x = 0$ with $\dot x>0$. The fourth coordinate, $p_x$, follows from the energy.

The map on this plane preserves area. To see why, take a closed loop of starting points in the section and follow each to its next crossing. The Poincaré–Cartan theorem of Hamiltonian mechanics (quoted here) states that

$$
\oint\left(p_x\,\dd x + p_y\,\dd y - H\,\dd t\right)
$$

has the same value on any two loops that encircle the same tube of trajectories. Both of our loops lie in $x = 0$, so $\dd x = 0$. On both $H$ is the constant $E$, and $\oint\dd t = 0$ round a closed loop. What remains is $\oint p_y\,\dd y$, the area inside the loop, and it is the same before and after.

So a regular orbit, confined to a torus, draws a closed curve, and a chaotic one spreads over an area. This is how Hénon and Heiles found chaos in a model of stellar motion in 1964; their sections are on the page on [Hamiltonian chaos](hamiltonian-chaos.md). The [standard map](standard-map.md) is a map of this type given directly by a formula. In a dissipative system $P$ contracts area on average instead.

## Practical points and common mistakes

- **Finding the crossing.** An integrator steps over the surface. Interpolate, or use Hénon's trick: once $x$ has changed sign, take $x$ as the independent variable (divide every equation by $\dot x$) and make one step of exactly $-x$.
- **Recording both directions.** Counting upward and downward crossings together superimposes two different pictures.
- **Too few points.** A curve with a very long filling time looks like isolated points, and a thin chaotic layer looks like a curve. Follow the orbit longer or zoom in before deciding.
- **A badly chosen surface.** If some orbits never cross it, or touch it tangentially, the section misses them or shows breaks that are not in the motion.
- **More dimensions.** With three degrees of freedom the section has four dimensions, and a plane picture is only a projection in which tori overlap.

## Connections

The method rests on [phase space](phase-space.md) and on the [fixed points](fixed-points.md) of maps. It is used to study [limit cycles](limit-cycles.md) and strange attractors, and the study of one-dimensional maps such as the [logistic map](logistic-map.md) is motivated by it.
