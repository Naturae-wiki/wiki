---
id: atomic-molecular-optical-physics/radiation-matter-interaction/optical-bloch-equations
title: Optical Bloch equations
summary: Equations for the density matrix of a driven two-level atom including spontaneous emission and dephasing.
prerequisites:
  - atomic-molecular-optical-physics/radiation-matter-interaction/rabi-oscillations
  - atomic-molecular-optical-physics/radiation-matter-interaction/spectral-linewidths
tags: [optical-bloch-equations, two-level-atom, density-matrix, saturation, power-broadening]
aliases: [equazioni di Bloch ottiche]
references:
  - title: Maxwell–Bloch equations
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Maxwell%E2%80%93Bloch_equations
    license: CC-BY-SA-4.0
    note: Checked the dipole and rotating-wave approximations, the density-matrix form, exponential decay for spontaneous emission and the analogy with the Bloch equations of magnetic resonance.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two earlier pages describe opposite extremes. In [Rabi oscillations](rabi-oscillations.md) a laser drives an atom up and down for ever. In [spectral linewidths](spectral-linewidths.md) an excited atom with no laser simply decays. A real atom in a laser beam does both at once: the light drives it, while spontaneous emission and collisions disturb it at random. The **optical Bloch equations** combine the two. They tell how the oscillation dies out, how much light an atom can scatter, and why a strong laser makes a line broader.

## Why amplitudes are not enough

After a spontaneous emission at an unknown moment, we no longer know the amplitudes $c_a$ and $c_b$ of the atom. Some atoms of a sample have just emitted, others have not. We need averages over all these histories. For a two-level atom with lower state $a$ and upper state $b$, four averages contain everything that can be predicted:

$$
\rho_{aa}=\overline{|c_a|^2},\qquad \rho_{bb}=\overline{|c_b|^2},\qquad \rho_{ba}=\overline{c_b\,c_a^*},\qquad \rho_{ab}=\rho_{ba}^*,
$$

where the bar is the average over many identically prepared atoms. Together they form the **density matrix** $\rho$. Its elements are pure numbers, not to be confused with the spectral energy density $\rho(\omega)$ of the earlier pages. The diagonal elements are the **populations**, with $\rho_{aa}+\rho_{bb}=1$. The element $\rho_{ba}$ is the **coherence**. It measures how far the atoms oscillate in step, and the average oscillating dipole of the sample is proportional to it. If the phases of the atoms are random, $\rho_{ba}=0$, even when each atom is in a superposition.

## The equations

As on the page about Rabi oscillations, the amplitudes are taken in the frame rotating at the light frequency $\omega$, $\Omega$ is the Rabi frequency and

$$
\Delta=\omega-\omega_{ba}
$$

is the detuning, positive for light above resonance. Let $\Gamma$ be the spontaneous decay rate from $b$ to $a$, and $\gamma$ the decay rate of the coherence. All four quantities are in $\mathrm{s^{-1}}$. The optical Bloch equations are

$$
\dot\rho_{bb}=\frac{i\Omega}{2}(\rho_{ba}-\rho_{ab})-\Gamma\rho_{bb},\qquad
\dot\rho_{ba}=(i\Delta-\gamma)\,\rho_{ba}-\frac{i\Omega}{2}(\rho_{aa}-\rho_{bb}),
$$

with $\rho_{aa}=1-\rho_{bb}$ and

$$
\gamma=\frac\Gamma2+\gamma_\varphi,\qquad \gamma_\varphi\ge0 .
$$

Here $\gamma_\varphi$ is the rate of **pure dephasing**: events that disturb the phase and leave the populations unchanged, such as the phase-changing collisions of *Doppler and collisional broadening*. In the language of magnetic resonance, $T_1=1/\Gamma$ and $T_2=1/\gamma$, so that $T_2\le2T_1$.

## Derivation

**The light.** In the rotating-wave approximation the amplitudes obey $\dot c_a=-\tfrac i2\Omega\,c_b$ and $\dot c_b=i\Delta\,c_b-\tfrac i2\Omega\,c_a$. Use the product rule:

$$
\frac{\dd}{\dd t}|c_b|^2=\dot c_bc_b^*+c_b\dot c_b^*=-\frac{i\Omega}{2}c_ac_b^*+\frac{i\Omega}{2}c_bc_a^*,
$$

$$
\frac{\dd}{\dd t}(c_bc_a^*)=\dot c_bc_a^*+c_b\dot c_a^*=i\Delta\,c_bc_a^*-\frac{i\Omega}{2}|c_a|^2+\frac{i\Omega}{2}|c_b|^2 .
$$

Averaging gives the terms in $\Omega$ and $\Delta$.

**Spontaneous emission.** It empties $b$ at the rate $\Gamma\rho_{bb}$ and fills $a$ at the same rate. For the coherence, the page on linewidths showed that the dipole of a decaying atom falls as $e^{-\Gamma t/2}$. This contributes $-\tfrac12\Gamma\rho_{ba}$. The atoms that have emitted are in $a$ and contribute no coherence.

**Dephasing.** If random phase jumps strike at the rate $\gamma_\varphi$, the average of $c_bc_a^*$ over the atoms falls as $e^{-\gamma_\varphi t}$ and the populations do not change.

Adding the decay terms to those of the light assumes that each process is unaffected by the other. This holds if the disturbances are much shorter than $1/\Omega$, $1/|\Delta|$ and the decay times.

## The Bloch vector

Three real numbers carry the same information:

$$
u=\rho_{ba}+\rho_{ab},\qquad v=i(\rho_{ba}-\rho_{ab}),\qquad w=\rho_{bb}-\rho_{aa}.
$$

Here $w$ is the **inversion**, $-1$ in the lower state and $+1$ in the upper one, while $u$ and $v$ describe the parts of the dipole oscillating in phase and a quarter of a cycle out of phase with the field. Substituting,

$$
\dot u=\Delta\,v-\gamma u,\qquad \dot v=-\Delta\,u-\Omega\,w-\gamma v,\qquad \dot w=\Omega\,v-\Gamma(w+1).
$$

Without decay these equations say that the vector $(u,v,w)$ turns about the fixed axis $(\Omega,0,-\Delta)$ at the rate $\sqrt{\Omega^2+\Delta^2}$, the generalized Rabi frequency. They have the form of the equations that Felix Bloch wrote for nuclear magnetization, hence the name. Loss of coherence shrinks $u$ and $v$, and spontaneous emission also pulls $w$ towards $-1$.

## Steady state and saturation

Set the derivatives to zero. The first equation gives $u=\Delta v/\gamma$, the second then $v=-\Omega w\,\gamma/(\gamma^2+\Delta^2)$, and the third

$$
\rho_{bb}=\frac{1+w}{2}=\frac12\,\frac{S}{1+S},\qquad S=\frac{\Omega^2\gamma/\Gamma}{\gamma^2+\Delta^2}.
$$

The number $S$ is the **saturation parameter**. For weak light $\rho_{bb}\approx S/2$, proportional to intensity. For strong light $\rho_{bb}$ approaches $\tfrac12$ and does not exceed it: absorption and stimulated emission then balance.

With spontaneous emission alone, $\gamma=\Gamma/2$, and writing $s_0=2\Omega^2/\Gamma^2$ for the value of $S$ on resonance,

$$
\rho_{bb}=\frac{s_0/2}{1+s_0+4\Delta^2/\Gamma^2}.
$$

This is a Lorentzian in $\Delta$ of full width $\Gamma\sqrt{1+s_0}$. The increase over $\Gamma$ is called **power broadening**. The centre of the line saturates first while the wings keep growing.

![Left: excited population on resonance, starting from the lower state. For a Rabi frequency of 5Γ, solid, it makes damped oscillations about 0.49; for Γ, dashed, it slightly overshoots and settles at 1/3; for 0.3Γ, dotted, it rises slowly. Right: steady population against detuning for s₀ = 10, 1 and 0.1, with horizontal bars marking the full widths 3.32Γ, 1.41Γ and 1.05Γ; the dotted line marks the limit 0.5](../../../figures/atomic-molecular-optical-physics/radiation-matter-interaction/driven-damped-two-level-atom.svg)

**Approach to the steady state.** On resonance with $\gamma=\Gamma/2$, the equations for $v$ and $w$ have solutions $e^{\lambda t}$ with $\lambda^2+\tfrac32\Gamma\lambda+\tfrac12\Gamma^2+\Omega^2=0$, so

$$
\lambda=-\tfrac34\Gamma\pm\sqrt{\tfrac{1}{16}\Gamma^2-\Omega^2}.
$$

For $\Omega>\Gamma/4$ the population oscillates at $\sqrt{\Omega^2-\Gamma^2/16}$ inside an envelope $e^{-3\Gamma t/4}$. For $\Omega=5\Gamma$ the first maximum is $0.80$ instead of $1$.

## Worked example: sodium

Use the two-level transition of the sodium D2 line from the page on Rabi oscillations, with $\Gamma=6.18\times10^7\unit{s^{-1}}$, $\omega_{ba}=3.197\times10^{15}\unit{s^{-1}}$ and $d=2.12\times10^{-29}\unit{C\,m}$.

**Saturation intensity.** The condition $s_0=1$ means $\Omega=\Gamma/\sqrt2=4.37\times10^7\unit{s^{-1}}$. With $E_0=\hbar\Omega/d$ and $I=\tfrac12\varepsilon_0cE_0^2$ this gives $I_\text{sat}=63\unit{W/m^2}=6.3\unit{mW/cm^2}$, and $s_0=I/I_\text{sat}$.

**Scattering rate.** Each decay emits a photon, so the atom scatters $\Gamma\rho_{bb}$ photons per second. At $I=I_\text{sat}$ on resonance $\rho_{bb}=\tfrac14$ and the rate is $1.54\times10^7\unit{s^{-1}}$. At $\Delta=-\Gamma/2$ it is $\Gamma/6=1.03\times10^7\unit{s^{-1}}$. The upper limit is $\Gamma/2=3.09\times10^7\unit{s^{-1}}$. Each absorbed photon changes the velocity by $\hbar\omega/(Mc)=2.95\unit{cm/s}$, with $M$ the mass of the atom, so the largest acceleration is $9.1\times10^5\unit{m/s^2}$.

**With collisions.** Add dephasing at $\gamma_\varphi=1.23\times10^8\unit{s^{-1}}$, the collision rate of the example with $1\unit{kPa}$ of argon. Then $\gamma=1.54\times10^8\unit{s^{-1}}=2.49\,\Gamma$. The same light on resonance gives $S=\Omega^2/(\gamma\Gamma)=0.20$ and $\rho_{bb}=0.084$, one third of the previous value.

## Checks

**No decay.** With $\Gamma=\gamma=0$ and the atom initially in $a$, the equations return $\rho_{bb}=(\Omega^2/\Omega'^2)\sin^2(\Omega't/2)$, with $\Omega'=\sqrt{\Omega^2+\Delta^2}$.

**No light.** With $\Omega=0$, $\rho_{bb}$ decays as $e^{-\Gamma t}$. For weak light the steady line has full width $2\gamma=\Gamma+2\gamma_\varphi$, the natural plus the collisional width.

**Einstein's rate.** If the coherence relaxes much faster than the populations, setting $\dot\rho_{ba}=0$ gives $\dot\rho_{bb}=R(\rho_{aa}-\rho_{bb})-\Gamma\rho_{bb}$ with $R=\tfrac12\Omega^2\gamma/(\gamma^2+\Delta^2)$. Since $\int R\,\dd\Delta=\tfrac12\pi\Omega^2$, summing over the components of broadband light reproduces the absorption rate found for [electric dipole transitions](electric-dipole-transitions.md).

**Energy.** For weak resonant light and $\gamma=\Gamma/2$, the scattered power $\hbar\omega\Gamma s_0/2$ divided by the intensity is a cross-section, equal to $3\lambda^2/2\pi$. For sodium it is $1.7\times10^{-13}\unit{m^2}$, far larger than the atom itself.

## Common mistakes

- **Damping the coherence at the rate $\Gamma$.** Spontaneous emission alone damps it at $\Gamma/2$.
- **Expecting inversion from a steady laser.** In the steady state of these equations $w<0$ always. Inversion occurs during a transient, or with more than two levels.
- **Mixing definitions of saturation.** Some authors define the saturation intensity differently, by factors such as two. Here $s_0=1$ means $\rho_{bb}=\tfrac14$ on resonance.
- **Mixing signs.** Reversing the definition of $\Delta$ changes the sign of $u$, which decides whether light attracts or repels an atom.
- **Applying the equations to a line broadened by motion.** Each velocity has its own $\Delta$. Solve for each one, then average.

## Limits and connections

The model needs a closed pair of levels, light close to resonance, and an environment without memory. Real atoms may decay to other sublevels and stop interacting with the light. The decay terms are the simplest case of the *Lindblad equation* for open quantum systems. The dependence of the scattering rate on $\Delta$, combined with the Doppler shift, is the basis of *laser cooling*. When the atoms also act back on the light, the field must be calculated together with them, which leads to the *Maxwell–Bloch equations* used in laser theory.
