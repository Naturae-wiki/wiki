---
id: nuclear-physics/nuclear-reactions/nuclear-reaction-kinematics
title: Nuclear reaction kinematics
summary: Energy and momentum conservation in nuclear reactions, the Q-value and reaction thresholds.
prerequisites: [nuclear-physics/nuclear-properties/nuclear-mass]
tags: [nuclear-physics, nuclear-reactions, q-value, threshold-energy, conservation-laws]
aliases: [cinematica delle reazioni nucleari, Q-valore, energia di soglia]
references:
  - title: Q value (nuclear science)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Q_value_(nuclear_science)
    license: CC-BY-SA-4.0
    note: Checked the definition of the Q value from masses and from kinetic energies, and the sign convention for exothermic and endothermic reactions.
  - title: Threshold energy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Threshold_energy
    license: CC-BY-SA-4.0
    note: Checked the definition of threshold energy and the argument that momentum conservation makes it larger than the rest energy to be created.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When a projectile hits a nucleus and different particles come out, the details depend on the nuclear force, which is complicated. Yet a good part of the outcome can be predicted without knowing anything about that force. Energy and momentum are conserved, and together with the masses of the nuclei these two laws fix how much energy is released or absorbed, the smallest projectile energy at which the reaction can happen, and the energy of each product at each angle. This bookkeeping is called **reaction kinematics**. Experimenters use it in both directions: from known masses to predict energies, and from measured energies to deduce unknown masses and excited levels.

## The idea in words

Mass counts as energy. If the products are lighter than the nuclei that collided, the difference appears as extra kinetic energy. If they are heavier, kinetic energy must be spent to make up the difference. The amount gained or lost is the **Q value**.

One might expect a reaction that needs, say, $1.2\unit{MeV}$ to start as soon as the projectile has $1.2\unit{MeV}$. It does not. The projectile also brings momentum, and momentum cannot disappear, so the products must keep moving forward and carry some kinetic energy away. Only the part of the energy that is *not* tied to the overall motion can be converted. The threshold is therefore always higher than the energy deficit.

## Precise statement

Consider the reaction

$$
a+X\to b+Y,\qquad\text{written } X(a,b)Y,
$$

with projectile $a$, target $X$ at rest in the laboratory, light product $b$ and heavy product $Y$. Let $m_i$ be the masses and $T_i$ the kinetic energies. Conservation of total energy, $\sum(m_ic^2+T_i)$, gives two equivalent expressions for the Q value:

$$
Q=\left(m_a+m_X-m_b-m_Y\right)c^2=T_b+T_Y-T_a .
$$

A reaction with $Q>0$ is *exothermic*, one with $Q<0$ is *endothermic*, and elastic scattering has $Q=0$. As long as the charges balance, neutral-atom masses can be used, because the electron masses cancel as explained on the page on [nuclear mass](../nuclear-properties/nuclear-mass.md). If $Y$ is left in an excited state of energy $E_x$, its mass is larger by $E_x/c^2$ and the Q value is $Q-E_x$, where $Q$ is the ground-state value.

For an endothermic reaction the smallest laboratory kinetic energy of the projectile is

$$
T_\text{th}=-Q\,\frac{m_a+m_X+m_b+m_Y}{2m_X}\approx-Q\left(1+\frac{m_a}{m_X}\right).
$$

## Deriving the threshold

**Non-relativistic argument.** The centre of mass moves with velocity $V=m_av_a/(m_a+m_X)$, where $v_a$ is the projectile speed. The kinetic energy tied to that motion is

$$
\tfrac12(m_a+m_X)V^2=\frac{m_a}{m_a+m_X}\,T_a .
$$

It cannot be used, since the total momentum is conserved. What remains is the kinetic energy in the [centre-of-mass frame](../../mechanics/newtonian-dynamics/systems-of-particles.md),

$$
T_\text{cm}=T_a-\frac{m_a}{m_a+m_X}T_a=\frac{m_X}{m_a+m_X}\,T_a .
$$

After the reaction the kinetic energy in this frame is $T_\text{cm}+Q$, which cannot be negative. The smallest value allowed is zero, with the products at rest relative to each other. Setting $T_\text{cm}=-Q$ gives the approximate formula above.

**Exact argument.** For the whole system the combination $E^2-p^2c^2$ of total energy and momentum is the same in every inertial frame. Before the collision, in the laboratory, $E=(m_a+m_X)c^2+T_a$ and $p^2c^2=T_a^2+2T_am_ac^2$, so

$$
E^2-p^2c^2=(m_a+m_X)^2c^4+2m_Xc^2\,T_a .
$$

In the centre-of-mass frame the momentum is zero, and at threshold the products are at rest, so the same quantity equals $(m_b+m_Y)^2c^4$. Now replace $(m_b+m_Y)c^2$ by $(m_a+m_X)c^2-Q$ and solve:

$$
T_\text{th}=\frac{-2Q(m_a+m_X)c^2+Q^2}{2m_Xc^2}=-Q\,\frac{2(m_a+m_X)-Q/c^2}{2m_X},
$$

which is the exact formula, because $m_a+m_X-Q/c^2=m_b+m_Y$. For $|Q|$ of a few MeV, against nuclear rest energies of thousands of MeV, the two versions hardly differ.

## Energy of a product at a given angle

Let $b$ emerge at angle $\theta$ to the beam. Momentum conservation, $\vec p_Y=\vec p_a-\vec p_b$, gives after squaring $p_Y^2=p_a^2+p_b^2-2p_ap_b\cos\theta$. With $p_i^2=2m_iT_i$ this becomes

$$
m_YT_Y=m_aT_a+m_bT_b-2\sqrt{m_am_bT_aT_b}\,\cos\theta .
$$

Substituting $T_Y=Q+T_a-T_b$ eliminates the heavy product, which is often not observed, and leaves a quadratic equation for $\sqrt{T_b}$:

$$
(m_b+m_Y)\,T_b-2\sqrt{m_am_bT_a}\,\cos\theta\,\sqrt{T_b}-\left[m_YQ+(m_Y-m_a)T_a\right]=0 .
$$

If the square bracket is positive, the two roots have opposite signs and only the positive one makes sense: one energy for each angle. If the bracket is negative, both roots are positive for small angles and none exists at large ones. This happens, when $m_Y>m_a$, between the threshold and

$$
T_a=-Q\,\frac{m_Y}{m_Y-m_a}.
$$

The figure explains why. The laboratory velocity of $b$ is $\vec V+\vec u$, where $\vec u$ is its velocity in the centre-of-mass frame. Just above threshold $u<V$: every product is swept forward into a cone, and a given direction inside the cone cuts the circle of possible velocities twice.

![Left: the neutron velocity in the laboratory is the sum of the centre-of-mass velocity V and the neutron velocity u; when u is smaller than V one direction corresponds to two speeds. Right: neutron energy from protons on lithium-7 at 0, 30 and 90 degrees, double-valued between the threshold at 1.880 MeV and 1.920 MeV](../../../figures/nuclear-physics/nuclear-reactions/li7-pn-neutron-energy.svg)

## Worked examples

**Alpha particles on nitrogen,** $^{14}\mathrm N(\alpha,p)^{17}\mathrm O$. The atomic masses are $4.002603+14.003074=18.005677\unit{u}$ before and $1.007825+16.999132=18.006957\unit{u}$ after. With $1\unit{u}\,c^2=931.494\unit{MeV}$,

$$
Q=(18.005677-18.006957)\times931.494\unit{MeV}=-1.192\unit{MeV}.
$$

The threshold is $1.192\times(1+4.0026/14.0031)=1.533\unit{MeV}$. Take alphas of $7.687\unit{MeV}$, the energy of those emitted by polonium-214. The quadratic gives protons of $5.93\unit{MeV}$ at $0°$ and $4.42\unit{MeV}$ at $90°$. At $0°$ the oxygen nucleus receives $T_Y=7.687-1.192-5.929=0.566\unit{MeV}$. Oxygen-17 has an excited level at $0.871\unit{MeV}$, and protons that leave it excited form a second group, at $4.98\unit{MeV}$ in the forward direction. The spacing of such groups is how nuclear levels are mapped.

**Neutrons from lithium,** $^7\mathrm{Li}(p,n)^7\mathrm{Be}$. Here $Q=-1.644\unit{MeV}$ and the threshold is $1.8804\unit{MeV}$ from the approximate formula and $1.8806\unit{MeV}$ from the exact one. At threshold the neutron does not appear at rest: it moves with the centre of mass and has about $30\unit{keV}$.

**Deuterium and tritium,** $^3\mathrm H(d,n)^4\mathrm{He}$. The masses give $Q=+17.59\unit{MeV}$. If the initial kinetic energy is negligible, the products share the energy with equal and opposite momenta, so $T\propto1/m$ and the neutron takes the fraction $m_\alpha/(m_n+m_\alpha)=0.799$, or $14.05\unit{MeV}$. The alpha gets the remaining $3.54\unit{MeV}$. The relativistic value for the neutron is $14.03\unit{MeV}$, which shows the size of the error made by $p^2=2mT$.

## Checks

- **Dimensions.** Every term of the quadratic is a mass times an energy. The threshold is $Q$ times a ratio of masses.
- **Heavy target.** If $m_X\to\infty$, $T_\text{th}\to-Q$: a very heavy target absorbs momentum while taking almost no energy.
- **Elastic limit.** For $Q=0$, $m_b=m_a$, $m_Y=m_X$ and $\theta=0$, one root is $T_b=T_a$, the case in which nothing happens. The rest is the ordinary theory of [elastic collisions](../../mechanics/newtonian-dynamics/elastic-collisions.md).
- **Equal masses.** For $m_a=m_X$ half the energy is tied to the centre of mass, and the threshold is about $-2Q$.

## Common mistakes and limits

- **Taking the threshold equal to $|Q|$.** For the nitrogen reaction the true threshold is $29\%$ higher.
- **Reversing the sign of $Q$.** In nuclear physics a positive $Q$ means energy released, opposite to the sign of the enthalpy change in chemistry.
- **Believing that $Q>0$ or $T_a>T_\text{th}$ guarantees a reaction.** Kinematics says what is allowed, not how likely it is. Two positive nuclei repel. For an alpha and nitrogen the electrostatic energy at contact is about $4\unit{MeV}$, more than the threshold, and at lower energies the reaction must rely on tunnelling.
- **Using atomic masses without counting electrons.** In reactions that create positrons the electron masses do not cancel, and $2m_ec^2=1.022\unit{MeV}$ must be included.
- **Applying the quadratic to three products.** It assumes exactly two. With three or more, a product seen at a fixed angle has a continuous range of energies.
- **Using $p^2=2mT$ too far.** At hundreds of MeV per nucleon, or whenever new particles are created, the relativistic expressions are needed.

## Connections

The Q value comes directly from the mass tables described under [nuclear mass](../nuclear-properties/nuclear-mass.md), and can equally be written as a difference of *binding energies*. The conservation laws are those of classical [conservation of momentum](../../mechanics/newtonian-dynamics/conservation-of-momentum.md), with rest energy added. *Compound nucleus reactions* and *direct reactions* explain what kinematics leaves open, namely how likely each outcome is and at which angles. *Nuclear fission* and *nuclear fusion* are the exothermic reactions of greatest practical interest. For collisions energetic enough to create particles, the exact argument above is developed under *relativistic kinematics*.
