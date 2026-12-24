---
id: atomic-molecular-optical-physics/cold-atoms-and-precision/magneto-optical-trap
title: Magneto-optical trap
summary: Trap combining laser cooling with a magnetic field gradient to confine and cool atoms.
prerequisites:
  - atomic-molecular-optical-physics/cold-atoms-and-precision/laser-cooling
  - atomic-molecular-optical-physics/one-electron-atoms/zeeman-effect
tags: [magneto-optical-trap, laser-cooling, zeeman-shift, radiation-pressure, cold-atoms]
aliases: [trappola magneto-ottica]
references:
  - title: Magneto-optical trap
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Magneto-optical_trap
    license: CC-BY-SA-4.0
    note: Checked the coil arrangement, the axial gradient twice the radial one, the circular polarization of the beams, repumping, the vacuum needed and the date of the 1987 sodium paper.
  - title: "Trapping, manipulating and probing ultracold atoms: a quantum technologies tutorial"
    author: L. Wolswijk, L. Cavicchioli, G. Vinelli et al.
    url: https://arxiv.org/abs/2510.20790
    license: CC-BY-4.0
    note: Checked the trapping mechanism, the first demonstration with sodium, the density limit near 10^11 atoms per cubic centimetre and its cause, and the dark-spot method (Sec. 2.1.3).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Laser cooling](laser-cooling.md) slows atoms but does not hold them. In optical molasses the force depends on velocity, not on position, so the cold atoms wander out of the beams. The **magneto-optical trap**, or MOT, adds two coils and the correct polarization of the light, and the same six laser beams then also push the atoms towards one point. The result is a small bright cloud, often millions of atoms or more, at a temperature below a millikelvin inside a vacuum chamber at room temperature. It is the starting point of most cold-atom experiments.

## The idea in words

In laser cooling the Doppler effect decides which beam an atom absorbs from. A moving atom selects the beam that opposes its motion. To make a trap we want an atom away from the centre to select the beam that pushes it back. Something must tell the atom where it is, and a magnetic field can do it.

By the [Zeeman effect](../one-electron-atoms/zeeman-effect.md) a field shifts the sublevels of an atom. Let the field be zero at the centre and grow in proportion to the distance, pointing in opposite directions on the two sides. On the right of the centre, one sublevel of the excited state comes down towards the frequency of the red-detuned light, and on the left another one does. The two sublevels are reached by light of opposite circular polarization. Give each polarization to the beam that pushes in the right direction, and an atom on either side is pushed inwards.

The field does not hold the atoms by its own force, which is tens of thousands of times weaker than the light in the example below. It works as a signpost that controls the radiation pressure.

## Precise statement

Take first one dimension and an atom with a lower level $a$ of angular momentum $0$ and an upper level $b$ of angular momentum $1$, with sublevels $m=0,\pm1$. The field along $z$ is $B=bz$, where the gradient $b$ is in $\mathrm{T/m}$. The levels $m=\pm1$ are shifted by $\pm\mu' bz$, where $\mu'$ is a magnetic moment of the order of the Bohr magneton $\mu_B$.

The light has detuning $\Delta=\omega-\omega_{ba}<0$ from the unshifted line and wave number $k$. The beam travelling towards $+z$ has polarization $\sigma^+$, which drives $m=0\to+1$. The beam travelling towards $-z$ has $\sigma^-$, which drives $m=0\to-1$. These labels refer to the fixed $z$ axis: a $\sigma^+$ photon carries angular momentum $+\hbar$ along $+z$, a $\sigma^-$ photon $-\hbar$, whatever the direction of travel.

Handedness is a different thing: it compares the angular momentum with the direction of travel. In the first beam $+\hbar$ along $+z$ is parallel to the motion of the light. In the second $-\hbar$ along $+z$ is $+\hbar$ along $-z$, again parallel to the motion. The two beams therefore have opposite $\sigma$ labels and the *same* handedness.

For small displacement and velocity $v$, the force is

$$
F=-\beta v-\kappa z,\qquad \kappa=\frac{\mu' b}{\hbar k}\,\beta,
$$

where $\beta$ is the friction coefficient of laser cooling and $\kappa$, in $\mathrm{N/m}$, is a spring constant. An atom of mass $M$ behaves as a [damped oscillator](../../mechanics/oscillations/damped-oscillator.md).

**In three dimensions** the field is made by two equal coaxial coils carrying opposite currents. It vanishes midway between them. Since $\nabla\cdot\vec B=0$, a gradient $b$ along the axis of the coils requires $-b/2$ along each perpendicular direction. Six beams are used, a pair along each axis. In the perpendicular directions the gradient has the opposite sign, so the circular polarizations are exchanged: both beams of each perpendicular pair have the handedness opposite to that of the axial pair. The gradient is also half as large, and the spring constant is $\kappa/2$.

## Derivation

An atom at $z$ with velocity $v$ sees the beam towards $+z$ at the frequency $\omega-kv$. The transition that this beam drives has the frequency $\omega_{ba}+\mu'bz/\hbar$. For the other beam both signs change. The effective detunings are

$$
\Delta_\pm=\Delta\mp\left(kv+\frac{\mu'bz}{\hbar}\right).
$$

The position enters in the same way as the velocity. All results of the page on laser cooling therefore hold if $kv$ is replaced by $kv+\mu'bz/\hbar$. In weak light, with $s_0\ll1$ the on-resonance saturation parameter of each beam and $\Gamma$ the decay rate,

$$
F=\frac{\hbar k\Gamma s_0}{2}\left[\frac{1}{1+4\Delta_+^2/\Gamma^2}-\frac{1}{1+4\Delta_-^2/\Gamma^2}\right].
$$

For small shifts this was $-\beta v$, with $\beta=8\hbar k^2s_0(|\Delta|/\Gamma)/(1+4\Delta^2/\Gamma^2)^2$. Replacing $v$ by $v+\mu'bz/\hbar k$ gives $F=-\beta v-\beta\mu'bz/\hbar k$, which is the stated force.

**The motion.** The equation $M\ddot z+\beta\dot z+\kappa z=0$ has solutions $e^{-\gamma t}$ with $\gamma=\big(\beta\pm\sqrt{\beta^2-4M\kappa}\big)/2M$. In a typical MOT $\beta^2$ is well above $4M\kappa$, so the motion is overdamped. The velocity first relaxes in the time $M/\beta$. After that friction and spring balance, $\beta v=-\kappa z$, and the atom creeps to the centre with the time constant

$$
\tau=\frac\beta\kappa=\frac{\hbar k}{\mu' b}.
$$

This time does not depend on the intensity or on the detuning.

**The size of the cloud.** If the light heats and cools as in molasses, the temperature is $T\ge\hbar\Gamma/2k_\text{B}$. By [equipartition](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md) $\kappa\langle z^2\rangle=k_\text{B}T$, and the density is a Gaussian of width $\sqrt{k_\text{B}T/\kappa}$.

## Worked example: a sodium trap

Take the sodium D2 line, with $\Gamma=6.18\times10^7\unit{s^{-1}}$, $k=1.066\times10^7\unit{m^{-1}}$, $M=3.818\times10^{-26}\unit{kg}$, and an axial gradient $b=0.10\unit{T/m}$, that is $1\unit{mT}$ per centimetre.

**Magnetic moment.** The cooling light drives the sublevel of the ground state with largest projection to that of the excited state. On the Zeeman page the first has $g_Jm_j=2\times\tfrac12=1$ and the second $\tfrac43\times\tfrac32=2$. The transition shifts by the difference, so $\mu'=\mu_B$, which is $1.40\unit{MHz}$ for each millimetre.

**Spring and friction.** With $s_0=0.1$ and $\Delta=-\Gamma/2$, $\beta=1.20\times10^{-21}\unit{kg/s}$. Then

$$
\tau=\frac{\hbar k}{\mu_B b}=1.2\unit{ms},\qquad \kappa=\frac\beta\tau=9.9\times10^{-19}\unit{N/m}.
$$

The undamped oscillation would have angular frequency $\sqrt{\kappa/M}=5.1\times10^3\unit{s^{-1}}$. This is less than $\beta/2M=1.6\times10^4\unit{s^{-1}}$, so the motion is indeed overdamped.

**Cloud size.** At the Doppler temperature of $236\unit{\mu K}$, $\sqrt{k_\text{B}T/\kappa}=57\unit{\mu m}$ along the axis and $81\unit{\mu m}$ across it. If the axis is vertical, gravity displaces the centre by $Mg/\kappa=0.4\unit{\mu m}$, with $g$ the acceleration of free fall.

**Light against magnet.** The magnetic force on an atom of moment $\mu_B$ is at most $\mu_Bb=9.3\times10^{-25}\unit{N}$, only $2.5$ times its weight. The radiation force can reach $\hbar k\Gamma/2=3.5\times10^{-20}\unit{N}$, larger by a factor $3.7\times10^4$.

## Capturing atoms from a gas

A MOT can be filled from a vapour at room temperature. The linear formula does not apply to fast atoms, but the full force can be followed numerically.

![Left: energy levels of an atom in a field proportional to z. The labels σ+ and σ− refer to the fixed z axis. At z > 0 the level m = −1 comes down to the energy of the red-detuned light, so the atom absorbs mostly from the σ− beam, which pushes it back to the centre. Right: velocity against position for sodium atoms entering beams that extend from −10 to 10 mm. Those of 10, 20, 30 and 34 m/s are captured, solid; those of 36 and 50 m/s cross the trap, dashed](../../../figures/atomic-molecular-optical-physics/cold-atoms-and-precision/mot-levels-and-capture.svg)

The figure uses $s_0=1$ for each beam and $\Delta=-2\Gamma$, in one dimension. This light is not weak, so the $1$ in the denominators of the force is replaced by $1+2s_0$, a simple estimate of the saturation by both beams. The largest velocity captured is about $35\unit{m/s}$. The captured atoms join a common line, $v=-z/\tau$, which is the slow creep found above.

In a gas at $300\unit{K}$ the most probable speed of sodium is $466\unit{m/s}$. Only a fraction $3\times10^{-4}$ of the atoms is slower than $35\unit{m/s}$. They are enough, because collisions with the walls continually replace them. If atoms are captured at the rate $L$ and each one is lost at the rate $\gamma_\text{l}$ through collisions with the background gas, then $\dot N=L-\gamma_\text{l}N$ and the number tends to $L/\gamma_\text{l}$. A good vacuum keeps the losses small. Larger numbers are obtained by first slowing an atomic beam.

## Checks

**Dimensions.** $\mu'b$ is $\mathrm{(J/T)(T/m)}=\mathrm{N}$ and $\hbar k$ is $\mathrm{N\,s}$, so $\tau$ is a time.

**No gradient.** For $b\to0$, $\kappa\to0$ and $\tau\to\infty$: the trap becomes molasses.

**Signs.** With $b>0$ and the beams as above, $\kappa>0$ needs $\Delta<0$. Reversing the current in the coils, or exchanging the two polarizations, turns the trap into a repeller, while the cooling remains.

## Common mistakes

- **Calling it a magnetic trap.** Without the light, the field of this example would hold only atoms in suitable sublevels, with a force at most $2.5$ times their weight. Purely magnetic traps normally use stronger gradients.
- **Confusing $\sigma^\pm$ with handedness.** The two beams of a pair are $\sigma^+$ and $\sigma^-$ about one fixed axis, but have the same handedness about their own directions of travel. Some texts call them opposite in handedness, meaning the fixed axis. A plain mirror is not enough to make the second beam from the first: it reverses the direction of travel and keeps the angular momentum along $z$, so $\sigma^+$ stays $\sigma^+$. A quarter-wave plate in front of the mirror, crossed twice, gives $\sigma^-$.
- **Expecting an atom to swing like a pendulum.** The motion is usually overdamped.
- **Applying the single-atom formula to a dense cloud.** See below.

## Limits and connections

**Density.** Atoms in a cloud absorb light scattered by their neighbours, which pushes them apart. Above roughly $10^{11}$ atoms per cubic centimetre this outward pressure matches the trapping force, and additional atoms make the cloud larger instead of denser. A *dark-spot* trap reduces the effect by keeping the central atoms in a level that does not absorb.

**Real atoms.** The $0\to1$ model shows the mechanism. In alkali atoms the lower level has several sublevels. The same polarizations that trap also produce sub-Doppler cooling near the centre, where the field is weak. A repumping laser is needed as in molasses.

The first magneto-optical trap, reported in 1987, held sodium. The method has since been extended to many elements and to a few molecules. A MOT alone does not reach quantum degeneracy. Its atoms are transferred to a magnetic or optical trap and cooled by evaporation to form *Bose-Einstein condensates*. They are also loaded into *optical lattices* or released into *atomic clocks* and *atom interferometers*.
