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

Newton's second law, $\vec F = m\vec a$, becomes predictive only once the forces are specified. This page collects the force laws most often needed in [Newton's laws](newtons-laws.md) problems; each is an empirical model with a limited range of validity.

## Weight

Near the surface of the Earth, a body of mass $m$ is pulled towards the ground by its weight $\vec W = m\vec g$, where $g \approx 9.81\unit{m/s^2}$ is the local free-fall acceleration. All bodies fall with the same acceleration because the gravitational force is proportional to the same mass $m$ that appears in $\vec F = m\vec a$. A support exerts a **normal force** $\vec N$, perpendicular to the surface, which adjusts itself to prevent penetration.

## Friction

Between two dry surfaces in contact, friction acts tangentially to the surface and opposes the relative sliding (or its tendency). With $N$ the magnitude of the normal force:

- **Static friction**: $f_s \le \mu_s N$, where $\mu_s$ is the coefficient of static friction. The force takes whatever value is needed to prevent sliding, up to the maximum $\mu_s N$.
- **Kinetic friction**: $f_k = \mu_k N$, constant in magnitude while sliding, with $\mu_k$ usually slightly smaller than $\mu_s$.

The coefficients are dimensionless. Friction does not depend on the contact area in this model.

**Example 1.** A block rests on a plane inclined at angle $\theta$. Along the plane, gravity contributes $mg\sin\theta$ and the normal force is $N = mg\cos\theta$. It begins to slide when $mg\sin\theta = \mu_s mg\cos\theta$, that is when $\tan\theta = \mu_s$. For $\mu_s = 0.4$, $\theta = \arctan 0.4 \approx 21.8^\circ$.

**Example 2.** A $2\unit{kg}$ block slides down a $30^\circ$ incline with $\mu_k = 0.2$. Then $a = g(\sin\theta - \mu_k\cos\theta) = 9.81\,(0.5 - 0.1732) \approx 3.21\unit{m/s^2}$, independent of the mass.

## Elastic force

A spring stretched or compressed by $x$ from its natural length exerts the restoring force of **Hooke's law**,

$$
F = -kx
$$

where $k$ is the spring constant in $\mathrm{N/m}$ and the sign says the force opposes the displacement. It holds for small deformations. A spring with $k = 200\unit{N/m}$ stretched by $0.05\unit{m}$ pulls back with $10\unit{N}$. A mass $m$ on the spring obeys $m\ddot x = -kx$, whose solution oscillates with angular frequency $\omega = \sqrt{k/m}$.

## Viscous forces

A body moving through a fluid with velocity $\vec v$ feels a drag opposing the motion. At low speeds it is approximately linear, $\vec F = -b\vec v$ with $b$ in $\mathrm{kg/s}$; at high speeds it is approximately quadratic, $F = c\,v^2$ with $c$ in $\mathrm{kg/m}$. For a body falling from rest under gravity and linear drag, $m\dot v = mg - bv$ gives

$$
v(t) = v_t\left(1 - e^{-t/\tau}\right), \qquad v_t = \frac{mg}{b}, \quad \tau = \frac{m}{b}
$$

so the velocity approaches the **terminal velocity** $v_t$ over the time $\tau$. For $b \to 0$ one recovers free fall, $v \to gt$, since $1 - e^{-t/\tau} \approx t/\tau$. With quadratic drag, terminal velocity is instead $v_t = \sqrt{mg/c}$. Dimensional check: $mg/b$ has dimensions $[M][L][T]^{-2}\,/\,([M][T]^{-1}) = [L][T]^{-1}$.
