---
id: mechanics/nonlinear-dynamics-and-chaos/limit-cycles
title: Limit cycles
summary: Isolated closed trajectories in phase space that attract or repel nearby motion, describing self-sustained oscillations such as those of the van der Pol oscillator.
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/fixed-points]
tags: [dynamical-systems, oscillations, stability]
aliases: [cicli limite]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A limit cycle is a closed trajectory in [phase space](phase-space.md) that is isolated: neighbouring trajectories are not closed but spiral towards it or away from it. Stable limit cycles describe self-sustained oscillations, whose amplitude and period are fixed by the system itself rather than by the initial conditions: the beating heart, a bowed violin string, a clock escapement, a laser above threshold.

## Definition and contrast with conservative orbits

For an autonomous system $\dot{\vec x} = \vec f(\vec x)$, a periodic orbit is a trajectory with $\vec x(t+T) = \vec x(t)$ for some least period $T > 0$. It is a limit cycle if some neighbourhood of it contains no other periodic orbit. The closed orbits of a harmonic oscillator are not limit cycles: they come in a continuous family, one for each energy, and a perturbed trajectory simply moves to a neighbouring orbit. This is general: a conservative (Hamiltonian) system cannot have an attracting limit cycle, because by [Liouville's theorem](../hamiltonian-mechanics/liouvilles-theorem.md) the flow preserves phase-space area, while an attracting cycle would shrink a ring of initial conditions around it. Limit cycles require a balance between energy input and dissipation, so they belong to non-conservative systems.

## Stability: Floquet multipliers and the Poincaré map

To decide whether a cycle attracts, pick a surface $\Sigma$ crossing it transversally and follow each nearby trajectory until it next returns to $\Sigma$. This defines the **Poincaré map** $P:\Sigma\to\Sigma$, of which the cycle is a fixed point. Linearising $P$ there gives a matrix whose eigenvalues are the **Floquet multipliers** of the cycle, and the cycle is asymptotically stable if all of them have modulus less than $1$. (The linearised flow over one period has one more multiplier, exactly $1$, along the orbit itself, which is excluded.) In the plane there is a single non-trivial multiplier,

$$
\mu = \exp\left(\oint_0^T \nabla\cdot\vec f\big(\vec x(t)\big)\,\dd t\right),
$$

where the integral of the divergence $\nabla\cdot\vec f$ is taken once around the cycle: the cycle is stable when the average divergence along it is negative.

## Existence and non-existence in the plane

Two classical results, both stated here without proof, control limit cycles of planar systems with continuously differentiable $\vec f$. The **Poincaré–Bendixson theorem**: if a forward trajectory remains in a closed and bounded region $R$ of the plane that contains no fixed point, then the trajectory is a periodic orbit or approaches one as $t\to\infty$. One usually applies it by building a trapping annulus, with the flow pointing inward on both boundaries and an unstable fixed point excised from the middle. The theorem relies on the Jordan curve theorem and fails in three or more dimensions, which is why chaos needs at least three phase-space dimensions in a flow. The **Bendixson–Dulac criterion**: if, on a simply connected region, $\nabla\cdot(g\vec f)$ has a constant sign and is not identically zero for some smooth function $g$ (with $g = 1$ the simplest choice), then that region contains no closed orbit.

## Worked examples

**A cycle in polar form.** Consider $\dot r = r(1 - r^2)$, $\dot\phi = 1$ in polar coordinates $(r,\phi)$. The circle $r = 1$ is a closed orbit of period $2\pi$. For $0 < r < 1$, $\dot r > 0$; for $r > 1$, $\dot r < 0$: trajectories spiral onto the circle from both sides, so it is a stable limit cycle and the origin is an unstable focus. Linearising in $\rho = r - 1$ gives $\dot\rho = (1 - 3r^2)|_{r=1}\,\rho = -2\rho$, so a deviation decays by the factor $\mu = e^{-2\cdot 2\pi} = e^{-4\pi}\approx 3.5\times10^{-6}$ per revolution. The divergence formula agrees: in Cartesian coordinates $\nabla\cdot\vec f = 2 - 4r^2$, which is $-2$ on the cycle, and $\exp(-2\cdot 2\pi)$ gives the same multiplier.

**The van der Pol oscillator.** The equation $\ddot x - \mu_\text{v}(1 - x^2)\dot x + x = 0$, with a dimensionless parameter $\mu_\text{v} > 0$, has negative damping for $|x| < 1$, which pumps energy in at small amplitude, and positive damping for $|x| > 1$, which removes it at large amplitude. It has a unique stable limit cycle for every $\mu_\text{v} > 0$. For small $\mu_\text{v}$, averaging the energy balance over one nearly harmonic period gives amplitude $2$ and period close to $2\pi$; a numerical integration with $\mu_\text{v} = 0.1$ gives an amplitude of $2.000$. For large $\mu_\text{v}$ the motion becomes a relaxation oscillation with period approaching $(3 - 2\ln 2)\,\mu_\text{v}$. In both limits the amplitude does not depend on how the oscillator was started, the hallmark of a limit cycle. When a limit cycle is born from a fixed point as a parameter changes, the event is a Hopf [bifurcation](bifurcations.md).
