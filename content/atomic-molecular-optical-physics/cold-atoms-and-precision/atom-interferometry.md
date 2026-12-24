---
id: atomic-molecular-optical-physics/cold-atoms-and-precision/atom-interferometry
title: Atom interferometry
summary: Interference of matter waves of atoms, used for precise measurement of gravity and rotation.
prerequisites: [atomic-molecular-optical-physics/cold-atoms-and-precision/laser-cooling]
tags: [atom-interferometry, matter-waves, gravimetry, sagnac-effect, raman-transitions]
aliases: [interferometria atomica, interferometro atomico]
references:
  - title: Atom interferometer
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Atom_interferometer
    license: CC-BY-SA-4.0
    note: Checked the first atom interferometers of 1991, the three-pulse sequence of Raman pulses and the list of applications.
  - title: Probing Gravity for one Minute with an Optical-Lattice Atom Interferometer
    author: C. D. Panda et al.
    url: https://arxiv.org/abs/2301.13315
    license: CC-BY-4.0
    note: Source of the one-minute coherence of atoms held in a lattice and of the limit of about three seconds for free fall in towers of 10 m.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An atom can travel along two paths at once and interfere with itself when the paths meet. The interference depends on everything that acts differently on the two paths, and gravity and rotation are among these. In an **atom interferometer** light plays the part of the mirrors and matter the part of the wave, the reverse of an optical interferometer. The falling atom becomes a test mass whose motion is read with a ruler made of light.

## The idea in words

In an optical interferometer a half-silvered mirror splits a beam, two mirrors turn the parts back, and a second half-silvered mirror combines them. Here a pulse of laser light does each job. When an atom absorbs light it also receives momentum. A pulse that excites the atom with probability one half leaves it in a superposition: one part unexcited and moving as before, the other excited and moving a little faster. The two parts drift apart. A second pulse exchanges their roles, so that they approach each other, and a third one combines them.

What does the interference measure? The light wave is a sequence of crests, evenly spaced like the marks of a ruler. At each pulse the atom records the phase of the light at the place where it is, which is a reading of its position. Three readings at equal intervals show whether the motion was uniform. If it was not, they give the acceleration.

## Precise statement

Three short pulses act at the times $0$, $T$ and $2T$. In terms of the [Rabi oscillation](../radiation-matter-interaction/rabi-oscillations.md) between two long-lived states $a$ and $b$ they are a π/2, a π and a π/2 pulse. Each transition is driven by *two* opposite laser beams: the atom absorbs a photon from one and is stimulated to emit into the other. Both steps push the same way, so the momentum given to the atom is $\hbar k$ with the **effective wave number**

$$
k=k_1+k_2\approx\frac{4\pi}{\lambda},
$$

in $\mathrm{m^{-1}}$, where $\lambda$ is the wavelength of each beam. This is a **Raman transition**. The probability that an atom of mass $M$, starting in $a$, ends in $b$ is

$$
P_b=\frac{1-\cos\phi}{2},\qquad \phi=\vec k\cdot\vec a\,T^2 ,
$$

where $\vec a$ is the constant acceleration of the atom relative to the lasers. In a frame rotating with angular velocity $\vec\Omega$, for an atom with velocity $\vec v$, the Coriolis acceleration $-2\vec\Omega\times\vec v$ contributes the phase

$$
\phi_\Omega=-2\,\vec k\cdot(\vec\Omega\times\vec v)\,T^2,\qquad |\phi_\Omega|=\frac{2M}{\hbar}\,\Omega A ,
$$

where in the second form $A$ is the area enclosed by the two paths and $\vec\Omega$ is perpendicular to it. This is the **Sagnac effect** for matter waves.

## Derivation

Let the beams be vertical and $z$ the height. At the position $z$ the light that drives the transition has the phase $kz$, apart from a constant. A transition $a\to b$ adds this phase to the amplitude, and $b\to a$ subtracts it.

**Phase from the light.** Compare the two paths that end in $b$.

- The *upper* path goes $a\to b$ at the first pulse, $b\to a$ at the second, $a\to b$ at the third. It collects $kz(0)-kz_\text{u}(T)+kz(2T)$.
- The *lower* path is unchanged at the first pulse and at the third, and goes $a\to b$ at the second. It collects $kz_\text{l}(T)$.

The difference is

$$
\phi=k\left[z(0)-2\,\bar z(T)+z(2T)\right],
$$

where $\bar z=(z_\text{u}+z_\text{l})/2$ is the midpoint of the two paths. The midpoint moves as $\bar z=z_0+(v_0+\tfrac12v_\text{r})t+\tfrac12at^2$, with $v_\text{r}=\hbar k/M$ the recoil velocity. The constant and the linear terms cancel in the bracket, and $\tfrac12a(-2T^2+4T^2)=aT^2$ remains. So $\phi=kaT^2$, whatever the initial position and velocity.

**Phase from the motion.** Between pulses each path also gains the phase $S/\hbar$, where $S$ is the time integral of $\tfrac12Mv^2-Mgz$. Let $\Delta z$ be the separation of the paths, $\Delta v=\Delta\dot z$, and $\bar v$ their mean velocity, with $\dot{\bar v}=-g$. The integrand differs by

$$
M\bar v\,\Delta v-Mg\,\Delta z=\frac{\dd}{\dd t}\left(M\bar v\,\Delta z\right).
$$

The mean velocity does not jump at the second pulse, because the two paths exchange their momenta. The integral is therefore $M\bar v\Delta z$ between the ends, where $\Delta z=0$. In a uniform field this contribution vanishes. The internal energies also cancel, since both paths spend the time $T$ in each state.

**Rotation.** Inserting $\vec a=-2\vec\Omega\times\vec v$ gives the first form of $\phi_\Omega$. With $\vec v$ perpendicular to $\vec k$, the paths form a parallelogram. Its area is $A=(v_\text{r}T)(vT)=\hbar kvT^2/M$, so $2k\Omega vT^2=2M\Omega A/\hbar$.

![Left: the two paths of a rubidium atom in the freely falling frame for T = 0.1 s, separated by at most 1.18 mm; solid lines are state a, dashed lines state b, and vertical double lines the pulses. Right: probability of state b against the chirp rate of the lasers for T = 10, 15 and 20 ms; the curves share a minimum at 25.146 MHz/s, where the chirp follows the falling atoms](../../../figures/atomic-molecular-optical-physics/cold-atoms-and-precision/light-pulse-interferometer.svg)

## Worked example: weighing gravity with rubidium

Take rubidium-87, $M=1.443\times10^{-25}\unit{kg}$, and $\lambda=780.24\unit{nm}$, so $k=1.611\times10^7\unit{m^{-1}}$ and $v_\text{r}=11.8\unit{mm/s}$. Let $T=0.1\unit{s}$ and $g=9.81\unit{m/s^2}$.

**Size of the phase.** The paths separate by $v_\text{r}T=1.18\unit{mm}$. The atoms fall $19.6\unit{cm}$ if released at rest. The phase is

$$
|\phi|=kgT^2=1.611\times10^7\times9.81\times0.01=1.58\times10^6\unit{rad},
$$

about $250\,000$ fringes.

**Noise.** As in *atomic clocks*, $N$ independent atoms give the phase with an error $1/\sqrt N$. For $N=10^6$ this is $10^{-3}\unit{rad}$, so one drop measures $g$ to $\delta g/g=6.3\times10^{-10}$. Since $\phi\propto T^2$, a tenfold longer $T$ would make this a hundred times smaller.

**Which fringe?** Because of the Doppler effect a falling atom sees the difference of the two laser frequencies change at the rate $kg/2\pi=25.1\unit{MHz/s}$. The lasers must follow with a steady change, a **chirp** $\beta$ in $\mathrm{Hz/s}$. The phase becomes $(kg-2\pi\beta)T^2$. One fringe corresponds to $4\times10^{-6}g$, so a single setting leaves many possible values. Repeating the measurement with different $T$ removes the ambiguity: in the range of the right panel the three curves have a common minimum only at $\beta=kg/2\pi$. The value of $g$ then follows from a frequency and a wavelength.

**Rotation.** Atoms with $v=2\unit{m/s}$ perpendicular to the beams enclose an area of $A=v_\text{r}vT^2=235\unit{mm^2}$. The rotation of the Earth, $\Omega=7.29\times10^{-5}\unit{s^{-1}}$, then shifts the phase by up to $47\unit{rad}$. A light interferometer of equal shape and area has the shift $2\omega\Omega A/c^2$, with $\omega$ the angular frequency of the light. For light of $780\unit{nm}$ this is smaller by $Mc^2/\hbar\omega=5\times10^{10}$. Optical gyroscopes make up for much of this with far larger areas and many more particles.

## What has been measured

- **Gravity.** A mobile instrument from Berlin reported in 2015 an accuracy of $39\unit{nm/s^2}$, or $4\times10^{-9}g$, and a long-term stability of $0.5\unit{nm/s^2}$ (arXiv:1512.05660).
- **Universality of free fall.** Two isotopes of rubidium fell for $2\unit{s}$ side by side. The relative difference of their accelerations was $(1.6\pm1.8\pm3.4)\times10^{-12}$, with statistical and systematic errors: consistent with zero (Stanford, 2020, arXiv:2005.11624). This tests the [equivalence principle](../../relativity/foundations-of-general-relativity/equivalence-principle.md) with quantum objects.
- **The fine-structure constant.** Interferometers that measure the recoil $\hbar k/M$ give $h/M$, and from it $\alpha$. Caesium gave $1/\alpha=137.035999046(27)$ in 2018 (arXiv:1812.04130). The rubidium value of 2020, quoted with updated masses as $137.0359992052(97)$ (arXiv:2508.06171), differs by more than five standard deviations. The disagreement is unexplained as far as we know.
- **Long times.** Free fall in a tower of $10\unit{m}$ gives less than about three seconds. Atoms held in an optical lattice stayed coherent for up to one minute (Berkeley, 2023).

## Checks

**Dimensions.** $kaT^2$ is $\mathrm{m^{-1}\cdot m\,s^{-2}\cdot s^2}$, a pure number. $M\Omega A/\hbar$ is $\mathrm{kg\,s^{-1}\,m^2/(J\,s)}$, also a pure number.

**Limits.** For $a=0$, $\phi=0$ and $P_b=0$: the three pulses add up to a full Rabi cycle. If lasers and atoms fall together, there is no relative acceleration and no phase.

**Two forms.** For the example, $2k\Omega vT^2$ and $2M\Omega A/\hbar$ both give $47.0\unit{rad}$.

## Common mistakes

- **Saying that gravity acts more on one path.** In a uniform field the phases of the motion cancel. The signal comes from the light, and measures the fall relative to the laser wavefronts.
- **Forgetting the mirror.** The acceleration is relative to the mirror that reflects the light. Its vibrations look like gravity, and they often dominate the noise.
- **Taking cold atoms for a condition of interference.** Each atom interferes with itself, and early experiments used thermal beams. Cold atoms allow long $T$ and keep the cloud small.
- **Dropping the factor two in $k$.** Two photons give twice the recoil of one.

## Limits and connections

The pulses were taken as instantaneous and the field as uniform. A gradient of $g$ makes the phase depend on the starting position and velocity. A pair of clouds at different heights uses this to measure the gradient itself, and cancels the vibrations common to both.

Several groups built the first atom interferometers in 1991. One of them, by Mark Kasevich and Steven Chu, used light pulses like those described here.

The page relies on [laser cooling](laser-cooling.md) for slow atoms and on [Rabi oscillations](../radiation-matter-interaction/rabi-oscillations.md) for the pulses. The two-pulse method of *atomic clocks* is a close relative that is designed to be insensitive to motion. *Bose-Einstein condensates* provide a still narrower velocity spread. The inertial force in $\phi_\Omega$ is the one of the page on the [Coriolis force](../../mechanics/kinematics/coriolis-force.md).
