---
id: atomic-molecular-optical-physics/cold-atoms-and-precision/laser-cooling
title: Laser cooling
summary: Reduction of atomic velocity using the momentum kicks from photons absorbed from red-detuned laser beams.
prerequisites: [atomic-molecular-optical-physics/radiation-matter-interaction/rabi-oscillations]
tags: [laser-cooling, optical-molasses, doppler-limit, radiation-pressure, cold-atoms]
aliases: [raffreddamento laser, raffreddamento Doppler]
references:
  - title: Doppler cooling
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Doppler_cooling
    license: CC-BY-SA-4.0
    note: Checked the principle, the origin of the Doppler limit, the 1975 proposals, the 1978 demonstration, the 1997 Nobel Prize and the need for repumping.
  - title: "Trapping, manipulating and probing ultracold atoms: a quantum technologies tutorial"
    author: L. Wolswijk, L. Cavicchioli, G. Vinelli et al.
    url: https://arxiv.org/abs/2510.20790
    license: CC-BY-4.0
    note: Checked the Doppler temperature formula, the sub-Doppler result for sodium (about 40 μK) and the Sisyphus and repumping mechanisms (Sec. 2.1).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Light usually warms what it falls on. Yet laser beams of the right colour can bring atoms from speeds of hundreds of metres per second to a gas colder than a thousandth of a kelvin, within milliseconds. The light does this by pushing. Each absorbed photon gives the atom a small kick, and the Doppler effect can be used to arrange that more kicks oppose the motion than assist it. Laser cooling is the first step of most experiments with ultracold atoms, and it gives the slow atoms used in the best clocks.

## The idea in words

Imagine walking in rain that falls equally from all sides. If you walk forward, more drops hit your front than your back, and you feel a drag. An atom between two opposite laser beams is in a similar situation, but the difference is made by frequency and not by counting drops.

The two beams have the same frequency, slightly *below* the atomic resonance. An atom at rest absorbs equally from both. An atom that moves sees the beam it runs into shifted up, towards resonance, and the beam that follows it shifted down, away from resonance. It therefore absorbs more of the photons that push against its motion. After each absorption it emits a photon in a random direction. The emission kicks average to zero, while the absorption kicks add up to a friction force.

Where does the energy go? The atom absorbs a photon of low frequency and, on average, emits one of higher frequency. The difference is taken from the kinetic energy and carried away by the light.

## Precise statement

Consider an atom of mass $M$ with a lower state $a$ and an upper state $b$, as on the page about [Rabi oscillations](../radiation-matter-interaction/rabi-oscillations.md). Light of angular frequency $\omega$ and wave number $k=\omega/c$ has detuning $\Delta=\omega-\omega_{ba}$, negative for red-detuned light, and Rabi frequency $\Omega$. The upper state decays by spontaneous emission at the rate $\Gamma$, in $\mathrm{s^{-1}}$. The strength of each beam is measured by the pure number $s_0=2\Omega^2/\Gamma^2$, proportional to its intensity.

Let the atom move with velocity $v$ along the axis of two opposite beams, with $s_0\ll1$ and $k|v|\ll\Gamma$. The average force on it is

$$
F=-\beta v,\qquad \beta=-8\hbar k^2 s_0\,\frac{\Delta/\Gamma}{\left(1+4\Delta^2/\Gamma^2\right)^2},
$$

where $\beta$, in $\mathrm{kg/s}$, is positive if $\Delta<0$. Because the light arrives in discrete photons, the friction does not stop the atom completely. The gas reaches the temperature

$$
k_\text{B}T=\frac{\hbar\Gamma}{4}\left(\frac{\Gamma}{2|\Delta|}+\frac{2|\Delta|}{\Gamma}\right),
$$

with $k_\text{B}$ the Boltzmann constant. It is lowest at $\Delta=-\Gamma/2$, where it takes the value

$$
T_\text{D}=\frac{\hbar\Gamma}{2k_\text{B}},
$$

called the **Doppler temperature** or Doppler limit. Three pairs of beams along perpendicular axes cool all components of the velocity. This arrangement is called **optical molasses**.

## Derivation of the force

**One beam.** Spontaneous emission interrupts the Rabi cycle, and the atom settles into a steady state with probability $\rho_{bb}$ of being in $b$. The *optical Bloch equations* give

$$
\rho_{bb}=\frac{s_0/2}{1+s_0+4\Delta^2/\Gamma^2}.
$$

The atom scatters $\Gamma\rho_{bb}$ photons per second. Each absorption transfers the momentum $\hbar k$ along the beam. The average force is therefore $\hbar k\Gamma\rho_{bb}$. It never exceeds $\hbar k\Gamma/2$, however strong the light.

**Doppler shift.** For an atom moving with velocity $v$ along $+z$, a beam travelling along $+z$ has the frequency $\omega-kv$, by the [Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md), and a beam travelling along $-z$ has $\omega+kv$. Their detunings are $\Delta\mp kv$.

**Two beams.** If the light is weak the two forces can be added, on average over a wavelength:

$$
F(v)=\frac{\hbar k\Gamma s_0}{2}\left[\frac{1}{1+4(\Delta-kv)^2/\Gamma^2}-\frac{1}{1+4(\Delta+kv)^2/\Gamma^2}\right].
$$

At $v=0$ the bracket vanishes. The derivative of the first fraction with respect to $v$, at $v=0$, is $8k\Delta/\Gamma^2$ divided by $(1+4\Delta^2/\Gamma^2)^2$. The second fraction has the opposite derivative, so the bracket is about $16k\Delta v/\Gamma^2$ divided by the same square. Multiplying by $\hbar k\Gamma s_0/2$ gives $F=-\beta v$ with the stated $\beta$.

![Left: force on an atom against velocity for a detuning of −Γ/2 in weak light. The pushes of the two beams, dashed and dotted, peak at −0.5 and +0.5 Γ/k; their sum, thick, is close to the thin friction line −βv at small velocity and fades beyond about Γ/k. Right: steady temperature against red detuning, with its minimum ħΓ/2 at a detuning of Γ/2](../../../figures/atomic-molecular-optical-physics/cold-atoms-and-precision/doppler-cooling-force.svg)

The friction is effective only for $|v|\lesssim\Gamma/k$. A faster atom is out of resonance with both beams.

## Derivation of the Doppler limit

Near $v=0$ both beams together scatter photons at the rate $R=\Gamma s_0/(1+4\Delta^2/\Gamma^2)$. Each scattering changes the momentum by two steps of size $\hbar k$, one for the absorption and one for the emission. In a one-dimensional model both steps are along $z$, with random signs. This is a random walk: the mean of $p^2$ grows by $2\hbar^2k^2$ per scattering, so the kinetic energy $p^2/2M$ grows at the rate $\hbar^2k^2R/M$.

Friction removes energy at the rate $-Fv=\beta v^2$. In the steady state the two rates are equal on average:

$$
\beta\langle v^2\rangle=\frac{\hbar^2k^2R}{M}\quad\Rightarrow\quad M\langle v^2\rangle=\frac{\hbar^2k^2R}{\beta}=\frac{\hbar\Gamma^2}{8|\Delta|}\left(1+\frac{4\Delta^2}{\Gamma^2}\right).
$$

For one direction of motion $M\langle v^2\rangle=k_\text{B}T$, by the [equipartition of energy](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md). This is the stated temperature. The intensity has cancelled, because it multiplies heating and friction alike. In terms of $x=2|\Delta|/\Gamma$ the bracket is $x+1/x$, smallest at $x=1$.

With three pairs of beams an atom scatters three times as many photons, but each emission kick has on average one third of its square along a given axis. For isotropic emission the result is unchanged.

## Worked example: sodium

Take the sodium D2 line, $\lambda=589.2\unit{nm}$, with $\Gamma=6.18\times10^7\unit{s^{-1}}$, $k=1.066\times10^7\unit{m^{-1}}$ and $M=3.818\times10^{-26}\unit{kg}$.

**Slowing a beam.** One photon changes the velocity by $\hbar k/M=2.95\unit{cm/s}$. Stopping an atom of $600\unit{m/s}$ takes about $2.0\times10^4$ photons. At the largest possible force the deceleration is $\hbar k\Gamma/2M=9.1\times10^5\unit{m/s^2}$, and the atom stops in $0.66\unit{ms}$ after $20\unit{cm}$. The initial Doppler shift $kv$ is $104\,\Gamma$, so a laser of fixed frequency would lose the atom after a small change of velocity. A *Zeeman slower* compensates the changing shift with a magnetic field that varies along the path.

**Molasses.** Let $s_0=0.1$ per beam and $\Delta=-\Gamma/2$. Then $\beta=0.1\,\hbar k^2=1.20\times10^{-21}\unit{kg/s}$, and the velocity decays with the time constant $M/\beta=32\unit{\mu s}$. The useful range is $\Gamma/k=5.8\unit{m/s}$.

**Final temperature.** $T_\text{D}=236\unit{\mu K}$. The typical velocity along one axis is $\sqrt{k_\text{B}T_\text{D}/M}=0.29\unit{m/s}$, about ten photon kicks. At $\Delta=-2\Gamma$ the temperature would be $502\unit{\mu K}$.

## Checks

**Dimensions.** $\hbar k^2$ is $\mathrm{J\,s\,m^{-2}}=\mathrm{kg/s}$, and $\hbar\Gamma$ is an energy.

**Signs.** For $\Delta>0$, $\beta<0$: blue-detuned light accelerates the atoms. For $\Delta=0$ there is no friction to first order in $v$, and the temperature formula diverges.

**Limits.** For $|\Delta|\gg\Gamma$ the temperature approaches $\hbar|\Delta|/2k_\text{B}$ and grows with detuning.

**Simulation.** Following $4000$ atoms that receive random kicks with the probabilities used above gives $k_\text{B}T/\hbar\Gamma=0.496$ at $\Delta=-\Gamma/2$, against the predicted $0.5$; the difference is statistical.

**Consistency.** The calculation needs many small kicks. The kinetic energy after one kick, $\hbar^2k^2/2M$, is $h\times25\unit{kHz}$ for sodium, much less than $\hbar\Gamma=h\times9.8\unit{MHz}$.

## Common mistakes

- **Tuning the laser to resonance to cool best.** On resonance the scattering is strongest, but the two beams push equally at small velocity.
- **Thinking that emission does the cooling.** The random emission kicks heat the atom. Emission is needed because it returns the atom to $a$ and carries away energy and entropy.
- **Taking the molasses for a trap.** The force depends on velocity and not on position. Atoms diffuse slowly out of the beams.
- **Regarding $T_\text{D}$ as an absolute limit.** It is a result for a two-level atom in weak light.

## Limits and connections

**Below the Doppler limit.** In 1988 sodium in optical molasses was found at about $40\unit{\mu K}$, roughly six times colder than the Doppler temperature. Sodium, like many other atoms, has several lower sublevels, whose energies are shifted by the light by amounts that can vary with the local polarization. When they do, an atom repeatedly climbs a hill of potential energy and is then transferred by the light to a valley, a process called **Sisyphus cooling**. In this kind of cooling the size of one photon kick sets the scale of what can be reached.

**Closed transitions.** Cooling needs thousands of scatterings, so the atom must always return to the same lower level. Alkali atoms sometimes fall into a second level created by the [hyperfine structure](../one-electron-atoms/hyperfine-structure.md), and an extra *repumping* laser brings them back. Most molecules have too many final states, although a few have been cooled.

**History.** The method was proposed in 1975, by Hänsch and Schawlow for free atoms and by Wineland and Dehmelt for trapped ions. It was first shown with ions in 1978. Chu, Cohen-Tannoudji and Phillips received the 1997 Nobel Prize for cooling and trapping atoms with laser light.

Adding a magnetic field gradient turns the molasses into a *magneto-optical trap*. Evaporation then leads from microkelvins to *Bose-Einstein condensates*. Slow atoms are also the basis of *atomic clocks*, *atom interferometry* and *optical lattices*.
