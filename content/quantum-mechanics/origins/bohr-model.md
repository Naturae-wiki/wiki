---
id: quantum-mechanics/origins/bohr-model
title: Bohr model
summary: Early model of hydrogen with quantized circular orbits and emission lines from jumps between energy levels.
prerequisites:
  - statistical-mechanics/quantum-statistics/blackbody-radiation
tags: [quantum-mechanics, hydrogen-atom, energy-levels, spectral-lines, history-of-physics]
aliases: [modello di Bohr, atomo di Bohr]
references:
  - title: Bohr model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bohr_model
    license: CC-BY-SA-4.0
    note: Checked the 1913 papers, the postulates, the hydrogen level energies, the reduced-mass argument for ionized helium, Moseley's law and the listed failures.
  - title: Hydrogen spectral series
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hydrogen_spectral_series
    license: CC-BY-SA-4.0
    note: Compared the computed Lyman and Balmer wavelengths and series limits with the tabulated ones, and checked the series names.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A hydrogen gas made to glow by an electric discharge does not emit all colours. It emits sharp lines at fixed wavelengths, and those in the visible include a red, a blue-green and two violet ones. The Bohr model of 1913 was the first theory to compute these wavelengths from the charge and mass of the electron and the Planck constant. It pictures the atom as a tiny planetary system in which only certain orbits are allowed. The picture of orbits was later abandoned, but the energy levels it gave for hydrogen, and the idea that light is emitted in jumps between levels, survived.

## The idea in words

An atom of hydrogen has a heavy, positively charged nucleus and one electron. By analogy with a planet, the electron might circle the nucleus, held by the electric attraction. Classical physics has two objections. An accelerated charge radiates, so the electron would lose energy and spiral into the nucleus in about $10^{-11}\unit{s}$. And as it spiralled, it would radiate a continuous range of frequencies, not sharp lines.

Bohr borrowed the quantum idea from the theory of [black-body radiation](../../statistical-mechanics/quantum-statistics/blackbody-radiation.md), where energy $hf$ is exchanged at frequency $f$, with $h$ the Planck constant. He assumed that the atom can exist only in a discrete set of states, like the rungs of a ladder. While it stays on a rung it does not radiate. When it drops to a lower rung, it emits one quantum of light that carries away the difference in energy. Discrete rungs give discrete differences, and so discrete lines.

## The assumptions

1. **Stationary states.** The electron moves on circular orbits that obey classical mechanics, but only some of these are allowed. On an allowed orbit the atom does not radiate.
2. **Quantum condition.** The allowed orbits are those whose [angular momentum](../../mechanics/angular-momentum/angular-momentum.md) is a whole multiple of $\hbar = h/2\pi = 1.055\times10^{-34}\unit{J\,s}$:
$$
L = m_\text{e}vr = n\hbar,\qquad n = 1,2,3,\dots
$$
Here $m_\text{e}$ is the electron mass, $v$ its speed, $r$ the radius of the orbit, and $n$ is the **principal quantum number**.
3. **Frequency condition.** In a jump from level $n_2$ to a lower level $n_1$ the atom emits light of frequency $f$ with
$$
hf = E_{n_2} - E_{n_1}
$$
Absorption of light of the same frequency produces the opposite jump.

These are postulates: within the model they are justified only by their success.

![Left: the orbits n = 1, 2, 3 to scale, with radii 1, 4 and 9 Bohr radii, and a jump from 3 to 2 that emits a photon. Right: energy levels of hydrogen, from −13.6 eV at n = 1 up to the ionization limit at 0, with the jumps of the Lyman series (solid), the Balmer series (dashed) and the Paschen series (dotted)](../../../figures/quantum-mechanics/origins/bohr-model.svg)

## Derivation of the levels

Treat the nucleus, of charge $+Ze$, as fixed. For hydrogen $Z=1$; keeping $Z$ covers ions with a single electron, such as $\mathrm{He^+}$ with $Z=2$. The elementary charge is $e$ and the vacuum permittivity is $\varepsilon_0$.

**Force.** The Coulomb attraction provides the centripetal force of the [circular motion](../../mechanics/newtonian-dynamics/dynamics-of-circular-motion.md):
$$
\frac{m_\text{e}v^2}{r} = \frac{Ze^2}{4\pi\varepsilon_0 r^2}
\quad\Rightarrow\quad m_\text{e}v^2r = \frac{Ze^2}{4\pi\varepsilon_0}
$$

**Speed.** Divide this equation by $m_\text{e}vr = n\hbar$. The left side becomes $v$:
$$
v_n = \frac{Ze^2}{4\pi\varepsilon_0\hbar}\,\frac1n = \frac{Z\alpha c}{n},\qquad \alpha = \frac{e^2}{4\pi\varepsilon_0\hbar c} \approx \frac{1}{137.036}
$$
where $c$ is the speed of light and the dimensionless number $\alpha$ is called the fine-structure constant.

**Radius.** From the quantum condition, $r = n\hbar/(m_\text{e}v_n)$, so
$$
r_n = \frac{n^2}{Z}\,a_0,\qquad a_0 = \frac{4\pi\varepsilon_0\hbar^2}{m_\text{e}e^2} = 5.292\times10^{-11}\unit{m}
$$
The length $a_0$ is the **Bohr radius**. It sets the size of atoms.

**Energy.** The kinetic energy is $K = \tfrac12m_\text{e}v^2$. The potential energy, taken as zero at infinite distance, is $U = -Ze^2/(4\pi\varepsilon_0r) = -m_\text{e}v^2 = -2K$, by the force equation. The total is $E = K + U = -K$, so
$$
E_n = -\frac12m_\text{e}v_n^2 = -\frac{Z^2}{n^2}\,\mathrm{Ry},\qquad \mathrm{Ry} = \frac{m_\text{e}e^4}{2(4\pi\varepsilon_0)^2\hbar^2} = 13.606\unit{eV}
$$
The energy is negative because the electron is bound. The state $n=1$ is the **ground state**; the levels crowd together towards $E=0$, where the electron is free. The **ionization energy** of hydrogen from its ground state is therefore about $13.6\unit{eV}$.

**Wavelengths.** With $hf = hc/\lambda$, the frequency condition becomes
$$
\frac1\lambda = Z^2R_\infty\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right),\qquad R_\infty = \frac{\mathrm{Ry}}{hc} = 1.09737\times10^7\unit{m^{-1}}
$$
where $R_\infty$ is the Rydberg constant. This has the form of the formula that had already been found empirically from the measured lines. Bohr's achievement was to derive it and to express the constant through $m_\text{e}$, $e$ and $h$.

**Moving nucleus.** The nucleus, of mass $M$, is not infinitely heavy, and both particles circle their common centre of mass. The only change is to replace $m_\text{e}$ by the reduced mass $\mu = m_\text{e}M/(m_\text{e}+M)$. For hydrogen this multiplies $R_\infty$ by $0.999456$, giving $R_\text{H} = 1.09678\times10^7\unit{m^{-1}}$.

## Worked example: lines of hydrogen

Jumps that end on $n_1 = 1$ form the *Lyman* series, those ending on $n_1=2$ the *Balmer* series, and those ending on $n_1=3$ the *Paschen* series.

**The red line, $3\to2$.** With the reduced mass included, $\mathrm{Ry}$ becomes $13.598\unit{eV}$ and the energies are $E_3 = -1.511\unit{eV}$ and $E_2 = -3.400\unit{eV}$, so the photon carries $1.889\unit{eV}$. Using $R_\text{H}$,
$$
\frac1\lambda = 1.09678\times10^7\left(\frac14 - \frac19\right)\unit{m^{-1}} = 1.52330\times10^6\unit{m^{-1}},\qquad \lambda = 656.5\unit{nm}
$$
This is the wavelength in vacuum; in air, whose refractive index is about $1.0003$, it is $656.3\unit{nm}$, the measured value.

**Others.** The next Balmer lines, from $n_2=4$, $5$ and $6$, come out at $486.3$, $434.2$ and $410.3\unit{nm}$ in vacuum. The series ends at $4/R_\text{H} = 364.7\unit{nm}$, in the ultraviolet. The first Lyman line, $2\to1$, has photon energy $10.2\unit{eV}$ and $\lambda = 121.6\unit{nm}$.

**Ionized helium.** Four times $R$ means that the $6\to4$ line of $\mathrm{He^+}$ nearly coincides with the $3\to2$ line of hydrogen. The heavier helium nucleus changes the reduced mass, and the prediction is $656.2\unit{nm}$ instead of $656.5\unit{nm}$. Agreement on this small difference was a convincing early success.

## Checks

**Dimensions.** $e^2/4\pi\varepsilon_0$ has units $\mathrm{J\,m}$. So $a_0$ has units $\mathrm{(J\,s)^2/(kg\,J\,m)} = \mathrm{J\,s^2/(kg\,m)} = \mathrm m$, and $\mathrm{Ry}$ has units $\mathrm{kg\,(J\,m)^2/(J\,s)^2} = \mathrm{kg\,m^2/s^2} = \mathrm J$.

**Speed.** In the ground state $v_1 = \alpha c = 2.19\times10^6\unit{m/s}$, less than one per cent of $c$. Non-relativistic mechanics is a good approximation for hydrogen, though not for large $Z$.

**Large orbits.** For large $n$ the quantum results should merge with classical physics, a requirement Bohr called the *correspondence principle*. Classically the electron radiates at its orbital frequency $v_n/(2\pi r_n) = 2\,\mathrm{Ry}/(hn^3)$. The jump $n+1\to n$ gives
$$
f = \frac{\mathrm{Ry}}{h}\left(\frac1{n^2}-\frac1{(n+1)^2}\right) = \frac{\mathrm{Ry}}{h}\,\frac{2n+1}{n^2(n+1)^2}\;\longrightarrow\;\frac{2\,\mathrm{Ry}}{h\,n^3}
$$
The ratio of the two is $0.375$ at $n=1$, $0.868$ at $n=10$ and $0.985$ at $n=100$.

## What the model gets wrong

- **Angular momentum.** The model gives $L=\hbar$ in the ground state. The correct value of the orbital angular momentum is zero.
- **Orbits.** An electron in a stationary state has no trajectory. Quantum mechanics replaces the orbit by a wave function spread around the nucleus; $a_0$ is the *most probable* distance in the ground state, not a fixed one.
- **More electrons.** The model fails already for the neutral helium atom, and it cannot explain the chemical bond.
- **Details of spectra.** It says nothing about the brightness of the lines, nor about their splitting into close components, called [fine structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md), and it does not account for the splitting in a magnetic field.

## Common mistakes

- **Linking the light to the orbital frequency.** The emitted frequency comes from the energy *difference*, and equals the orbital frequency only for large $n$.
- **Thinking that the electron can absorb any photon.** Between bound levels only the exact differences work. Above the ionization energy any photon energy is allowed, because the free electron can carry the excess.
- **Sign errors.** A higher $n$ means a *higher* (less negative) energy but a *lower* speed.
- **Taking "stationary" to mean "at rest".** It means that the energy and the other properties of the state do not change with time.

## Connections

The mechanics is that of [circular orbits](../../mechanics/gravitation-and-central-forces/circular-orbits.md), with the electric force in place of gravity. The model also guided the reading of X-ray spectra: Moseley's law of 1913 relates the frequency of a characteristic X-ray line to the nuclear charge through the $2\to1$ jump, with $Z$ reduced to about $Z-1$. The *de Broglie hypothesis* gives the quantum condition a meaning, as the condition that a wave closes on itself around the orbit. The full theory is the *hydrogen atom* solved with the Schrödinger equation, which gives the same $E_n$ without assuming orbits.
