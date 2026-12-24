---
id: particle-physics/overview/mandelstam-variables
title: Mandelstam variables
summary: Lorentz-invariant quantities s, t, u built from four-momenta, describing two-body scattering.
prerequisites: [particle-physics/overview/relativistic-kinematics]
tags: [particle-physics, scattering, kinematics, lorentz-invariance, crossing]
aliases: [variabili di Mandelstam]
references:
  - title: Mandelstam variables
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Mandelstam_variables
    license: CC-BY-SA-4.0
    note: Checked the metric convention, the 1958 introduction by Stanley Mandelstam, the description of the three channels and the existence of the sum rule.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When two particles collide and two come out, an experiment records energies and angles, and their values depend on who is looking. A proton that recoils slowly in a fixed-target laboratory is one of two fast, symmetric protons for an observer moving with the centre of mass. The physics of the collision cannot depend on that choice. The **Mandelstam variables** $s$, $t$ and $u$ are three numbers, the same in every frame, that contain everything there is to know about the kinematics of a two-body reaction (apart from spins). Stanley Mandelstam introduced them in 1958, and scattering amplitudes in particle physics are normally written in terms of them.

## The idea in words

Two questions characterize a collision. How much energy is available? And how violently were the particles deflected? The variable $s$ answers the first: it is the square of the total energy in the centre-of-mass frame. The variable $t$ answers the second: it measures the energy and momentum handed over from one particle to the other. The variable $u$ asks the second question again with the two outgoing particles exchanged, which matters when they are identical or when we cannot say which one "is" the scattered projectile.

There is also a pictorial meaning. Suppose the interaction happens through the exchange of a single intermediate particle. Either the two incoming particles merge into it and it then splits, or it travels from one to the other. In each case the square of the four-momentum it carries is one of the three variables. The left side of the figure shows the three possibilities, called **channels**.

![Left: exchange of one intermediate particle in the s, t and u channels, with the four-momentum it carries. Right: the Mandelstam plane for four particles of equal mass, where s, t and u are signed distances from three lines; the shaded wedges are the regions physically allowed in each channel, and the s-channel wedge starts at s = 4m²](../../../figures/particle-physics/overview/mandelstam-channels-and-plane.svg)

## Precise statement

Consider $1+2\to3+4$ with four-momenta $p_i=(E_i,\vec p_i)$ and masses $m_i$. We use $\hbar=c=1$ and the product $p\cdot q=E_pE_q-\vec p\cdot\vec q$, so that $p_i^2=m_i^2$, as in [relativistic kinematics](relativistic-kinematics.md). Energy and momentum conservation reads $p_1+p_2=p_3+p_4$. Then

$$
s=(p_1+p_2)^2=(p_3+p_4)^2,
$$

$$
t=(p_1-p_3)^2=(p_4-p_2)^2,
$$

$$
u=(p_1-p_4)^2=(p_3-p_2)^2 .
$$

All three are squares of four-vectors, hence Lorentz invariant, and are measured in $\mathrm{GeV^2}$ (or any energy squared). The second form of each follows from conservation. They are not independent:

$$
s+t+u=m_1^2+m_2^2+m_3^2+m_4^2 .
$$

So only two of them can be varied freely: one for the energy, one for the angle.

## Derivations

**The sum rule.** Expand the three squares:

$$
s+t+u=3m_1^2+m_2^2+m_3^2+m_4^2+2p_1\cdot(p_2-p_3-p_4).
$$

Conservation gives $p_2-p_3-p_4=-p_1$, so the last term is $-2m_1^2$, and the rule follows.

**Counting.** Why are two variables enough? The four momenta have 16 components. The four mass conditions and the four conservation equations leave 8. Six more are only a matter of the choice of frame, three for boosts and three for rotations. What remains is 2.

**Centre-of-mass frame.** Here $\vec p_1+\vec p_2=0$, so $s=(E_1+E_2)^2$ and $\sqrt s$ is the total energy. Let $p$ and $p'$ be the magnitudes of the momenta before and after, and $\theta$ the angle between $\vec p_1$ and $\vec p_3$. Then

$$
t=m_1^2+m_3^2-2E_1E_3+2pp'\cos\theta .
$$

At fixed $s$ the energies and momenta are fixed, so $t$ is a linear function of $\cos\theta$. For elastic scattering ($m_3=m_1$, $m_4=m_2$) we have $E_3=E_1$ and $p'=p$, and

$$
t=-2p^2(1-\cos\theta)=-4p^2\sin^2\frac\theta2 ,
$$

which is minus the square of the momentum transferred. It is zero for forward scattering and never positive. If all masses can be neglected, $p=\sqrt s/2$ and

$$
t=-\frac s2(1-\cos\theta),\qquad u=-\frac s2(1+\cos\theta),
$$

which indeed add up to $-s$.

**Target at rest.** If particle 2 is at rest and the scattering is elastic, the second form of $t$ gives $t=2m_2^2-2m_2E_4=-2m_2T_4$, where $T_4=E_4-m_2$ is the kinetic energy of the recoiling target. Measuring one recoil energy is enough to know $t$. In the same frame $s=m_1^2+m_2^2+2E_1m_2$.

**An invariant angular distribution.** The solid angle depends on the frame, but $\dd t$ does not. At fixed $s$, $\dd t=2pp'\,\dd\cos\theta$, while $\dd\Omega=2\pi\,\dd\cos\theta$ after integrating over the azimuth for a distribution symmetric about the beam. Therefore the differential cross section (effective area per unit solid angle) can be converted into an invariant one:

$$
\frac{\dd\sigma}{\dd t}=\frac{\pi}{pp'}\,\frac{\dd\sigma}{\dd\Omega}.
$$

## Channels, crossing and the physical regions

In relativistic quantum theory an incoming particle of momentum $p$ and an outgoing antiparticle of momentum $-p$ enter an amplitude in the same way. This is **crossing symmetry**. A single function $\mathcal M(s,t,u)$ describes $1+2\to3+4$ and also the reaction $1+\bar3\to\bar2+4$, where a bar marks an antiparticle. In the second reaction the total four-momentum is $p_1-p_3$, so $t$ now plays the role of energy squared. The reactions differ in the values the variables may take.

For four equal masses $m$, the original reaction needs $s\ge4m^2$, because each particle has at least its rest energy in the centre-of-mass frame, and $t\le0$, $u\le0$. The crossed reactions occupy the regions $t\ge4m^2$ and $u\ge4m^2$. The right side of the figure draws the three regions in one plane, where the sum rule is built into the geometry: the signed distances of any point from the three sides of an equilateral triangle add up to its height, here $4m^2$. The regions do not overlap, so passing from one reaction to another means continuing the amplitude analytically.

An exchanged particle of mass $M$ contributes a factor $1/(q^2-M^2)$, where $q^2$ is $s$, $t$ or $u$. In the $s$ channel $q^2$ is positive and can reach $M^2$, which produces a resonance peak in the cross section. In elastic $t$-channel exchange $q^2\le0$ and never reaches it. A massless photon gives $1/t$, which grows without limit in the forward direction.

## Worked examples

**Proton-proton elastic scattering.** A proton of total energy $E_1=10\unit{GeV}$ hits a proton at rest ($m=0.9383\unit{GeV}$), and the target recoils with kinetic energy $0.500\unit{GeV}$. Then

$$
s=2m^2+2mE_1=1.761+18.766=20.53\unit{GeV^2},\qquad\sqrt s=4.53\unit{GeV},
$$

$$
t=-2mT_4=-0.938\unit{GeV^2},\qquad u=4m^2-s-t=-16.07\unit{GeV^2}.
$$

In the centre-of-mass frame $p^2=s/4-m^2=4.25\unit{GeV^2}$, so $p=2.06\unit{GeV}$ and $\cos\theta=1+t/(2p^2)=0.890$. The scattering angle is $27.2°$ there. In the laboratory the projectile is deflected by only $5.7°$, but both descriptions give the same $t$.

**Massless limit.** In $e^+e^-\to\mu^+\mu^-$ at $\sqrt s=10\unit{GeV}$ the masses are negligible. A muon emitted at $\theta=60°$ to the electron has $t=-\tfrac{100}{2}(1-0.5)=-25\unit{GeV^2}$ and $u=-75\unit{GeV^2}$. The virtual photon created in the annihilation carries $q^2=s=100\unit{GeV^2}$.

## Checks

- **Dimensions.** Each variable is an energy squared. In $\dd\sigma/\dd t$ the factor $\pi/(pp')$ is an inverse energy squared, as needed to turn area per steradian into area per $\mathrm{GeV^2}$.
- **Backward scattering.** For $\theta=180°$ and equal masses, $t=-4p^2=4m^2-s$, and the sum rule gives $u=0$. The proton example confirms that $t$ cannot go below $-17.0\unit{GeV^2}$.
- **Threshold.** At $s=4m^2$ the momentum vanishes and $t=u=0$: the wedge closes to a point.
- **Slow particles.** In elastic scattering $-t=|\vec p_1-\vec p_3|^2$ exactly in the centre-of-mass frame, where particles 1 and 3 have the same energy. At low speed the momentum transfer is the same in every frame, so there $-t$ is simply the square of the ordinary momentum transfer.

## Common mistakes

- **Reading $t$ as a time.** The letter is only a label. It is an energy squared, usually negative.
- **Changing the sign convention.** With the opposite metric, some texts define $s=-(p_1+p_2)^2$. Check that $s$ comes out positive.
- **Assuming $t\le0$ always.** This holds for elastic scattering. With unequal masses $t$ can be slightly positive, and in a crossed channel it is large and positive.
- **Forgetting the masses in the sum rule.** $s+t+u=0$ is an approximation for energies far above all the masses.
- **Taking a channel for a process that can be singled out.** If several exchange diagrams lead to the same final state, their amplitudes add before squaring, and one cannot say through which channel a given event went.
- **Using only two invariants for more particles.** A reaction $2\to3$ needs five.

## Connections

The definitions extend the invariant mass of [relativistic kinematics](relativistic-kinematics.md), in the units of [natural units](natural-units.md). [Cross sections](cross-sections.md) become frame-independent functions when written as $\dd\sigma/\dd t$. The page on *phenomenological QED* expresses its results in $s$, $t$ and $u$ and uses crossing to pass from one process to another. In *deep inelastic scattering* the variable $-t$ reappears as $Q^2$, the resolving power of the probe, and the mass-shell poles in $s$, $t$ and $u$ are taken up in the theory of the *S-matrix*.
