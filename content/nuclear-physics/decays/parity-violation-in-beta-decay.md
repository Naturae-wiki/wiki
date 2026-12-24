---
id: nuclear-physics/decays/parity-violation-in-beta-decay
title: Parity violation in beta decay
summary: Experimental demonstration that weak interactions distinguish left from right, as in the Wu experiment.
prerequisites: [nuclear-physics/decays/beta-decay]
tags: [nuclear-physics, parity-violation, wu-experiment, weak-interaction, helicity]
aliases: [violazione della parità nel decadimento beta, esperimento di Wu]
references:
  - title: "Scientific Spirit of Chien-Shiung Wu: From Quantum Entanglement to Parity Nonconservation"
    author: Yu Shi
    url: https://arxiv.org/abs/2504.16978
    license: CC-BY-4.0
    note: Checked the theta-tau puzzle, the 1956 proposal of Lee and Yang, how the cobalt was polarized, the sign and near-maximal size of the asymmetry, the dates and the muon experiment.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Look at any process of mechanics or electromagnetism in a mirror. What you see could also happen in the real world: a planet circling the other way, a coil wound in the opposite sense. For a long time physicists assumed that this was true of every law of nature. In the winter of 1956-1957 an experiment on the [beta decay](beta-decay.md) of cobalt-60 showed that it is not. The mirror image of that decay, with most electrons leaving on the other side, does not occur. The weak interaction distinguishes left from right, and it does so as strongly as possible.

## The idea in words

A spinning nucleus has an axis, but nothing in its rotation prefers one end of the axis to the other. To call one end "up" we need a convention, the right-hand rule: curl the fingers in the sense of rotation, and the thumb gives the direction of the spin.

Now suppose that the nucleus emits electrons mostly from one end. The convention is no longer needed, since nature itself has marked one end. A mirror that contains the axis reverses the sense of rotation, and therefore the spin, but does not reverse a motion along the axis. If the real nucleus emits electrons opposite to its spin, its image emits them along its spin. The two situations are different, and if only one occurs, the law that governs the emission is not mirror symmetric.

The experiment is therefore simple to state: align the spins of many nuclei, and count the electrons that come out at the two ends.

## Precise statement

**Parity** is the operation that reverses all coordinates, $\vec r\to-\vec r$. It equals a reflection in a plane followed by a rotation of $180^\circ$. Since rotations are certainly symmetries, testing parity is the same as testing mirror symmetry.

Under parity a momentum $\vec p$ changes sign. An angular momentum $\vec r\times\vec p$ does not, because both factors change, and the same is true of a nuclear spin $\vec I$. The product $\vec I\cdot\vec p$ changes sign. A quantity like this, a number that changes sign under parity, is called a **pseudoscalar**.

If the forces respect parity, a process and its image are equally probable, and the average of every pseudoscalar must vanish. Conversely, a nonzero average of $\vec I\cdot\vec p$ proves that parity is violated. For electrons in an allowed decay the number per unit solid angle has the form

$$
W(\theta)=1+A\,P\,\frac vc\cos\theta .
$$

Here $\theta$ is the angle between the nuclear polarization and the electron momentum, $v$ is the speed of the electron and $c$ that of light. The **polarization** $P=\langle I_z\rangle/I$ lies between $0$ and $1$ ($I_z$ in units of $\hbar$). The number $A$, the *asymmetry parameter*, belongs to the transition. Parity symmetry requires $A=0$. For cobalt-60, $A=-1$.

## Why nobody had noticed

In the early 1950s two mesons, then called $\theta$ and $\tau$, seemed identical in mass and lifetime, but one decayed into a state of positive parity and the other into one of negative parity. In 1956 Tsung-Dao Lee and Chen Ning Yang considered the possibility that they were one particle and that the weak decay did not respect parity. They looked for evidence and found that parity had been well tested in strong and electromagnetic processes, but never in weak ones. Decades of work on beta decay had measured energies and rates, which are the same for a process and its mirror image. No one had set out to measure a pseudoscalar. Among the experiments they proposed was the decay of polarized cobalt-60, which came from discussions with Chien-Shiung Wu.

## The Wu experiment

Wu, an expert in beta decay, worked with Ernest Ambler and other low-temperature physicists at the National Bureau of Standards in Washington.

**The nucleus.** Cobalt-60 has $I^\pi=5^+$ and decays almost always to a $4^+$ level of nickel-60. The maximum electron energy is $0.318\unit{MeV}$. The large spin and magnetic moment make it comparatively easy to polarize.

**Polarization.** In a magnetic field $B$ at temperature $T$, the substate with $I_z=M$ is occupied in proportion to $e^{Mx}$, with $x=\mu B/(Ik_\text{B}T)$, $\mu=3.80\,\mu_N$ the magnetic moment, $\mu_N$ the nuclear magneton and $k_\text{B}$ the Boltzmann constant. To reach $P=0.60$ one needs $x=0.378$, that is $B/T=1.36\times10^3\unit{T/K}$. At $0.01\unit{K}$ this is still $13.6\unit{T}$. At room temperature the same field gives $P=2.5\times10^{-5}$. The solution was to place the cobalt in a thin surface layer of a paramagnetic crystal, cooled by *adiabatic demagnetization*. A weak external field aligns the electrons of the ions, and these produce a very strong field at the nuclei.

**Measurement.** An electron counter inside the cryostat recorded the rate with the polarizing field up and then down. Reversing the field, instead of moving the counter, avoids comparing two different instruments. The degree of polarization was monitored by the angular distribution of the gamma rays emitted by nickel-60. That distribution is symmetric between $\theta$ and $180^\circ-\theta$, so it shows alignment without testing parity. As the crystal warmed up, the polarization and the difference between the electron rates disappeared together.

**Result.** More electrons came out opposite to the spin. The results were submitted in January 1957 and published on 15 February, together with those of Richard Garwin, Leon Lederman and Marcel Weinrich, who had found the same violation in the decay of muons.

![Left: a cobalt-60 nucleus with spin up emits electrons mostly downwards. In the mirror the rotation and the spin are reversed but the electrons still go mostly down, a distribution that is never observed. Right: number of electrons against angle from the spin, for full polarization at the maximum energy (solid), polarization 0.6 at 0.10 MeV (dashed) and an unpolarized source (dotted)](../../../figures/nuclear-physics/decays/wu-experiment-mirror-and-asymmetry.svg)

## Derivation of the asymmetry

Why is $A=-1$ for cobalt-60? Three steps lead to the answer.

**Step 1: angular momentum fixes the lepton spins.** In an allowed decay the electron and the antineutrino carry no orbital angular momentum, so only their spins count. Take a fully polarized nucleus, $M=5$. The daughter has spin $4$ and at most $M=4$. The leptons must take away one unit along $z$, and two spins one half can do so only if *both* point along $+z$.

**Step 2: the weak interaction fixes the handedness.** The **helicity** of a particle is positive (right-handed) if its spin points along its momentum and negative (left-handed) if opposite. The weak interaction creates the electron in a left-handed (*chiral*) state. For a massless particle this means helicity exactly negative. For an electron of energy $E$ and momentum $p$, the Dirac equation gives the probabilities

$$
P_\text{left}=\frac{E+pc}{2E}=\tfrac12\left(1+\frac vc\right),\qquad P_\text{right}=\tfrac12\left(1-\frac vc\right).
$$

The antineutrino, whose mass is negligible, is always right-handed.

**Step 3: combine.** Let the electron travel at the angle $\theta$ to $z$. A spin one half that points along the momentum is found along $+z$ with probability $\cos^2(\theta/2)$; one that points against it, with probability $\sin^2(\theta/2)$. Since the spin must be along $+z$,

$$
W\propto P_\text{right}\cos^2\tfrac\theta2+P_\text{left}\sin^2\tfrac\theta2=\tfrac12\left(1-\frac vc\cos\theta\right).
$$

With $\cos^2\tfrac\theta2-\sin^2\tfrac\theta2=\cos\theta$ the last equality is direct. This is $A=-1$, with $P=1$. The direction of the antineutrino, which is not observed, contributes a separate factor and does not change this result. For partial polarization the asymmetry must be linear in $\langle I_z\rangle$, because $\cos\theta$ is the component of a vector, so $v/c$ is multiplied by $P$.

If the interaction had created left- and right-handed electrons equally, each with probability $\tfrac12$, the sum would be $\tfrac12$ at every angle.

## Worked example

Take electrons of kinetic energy $T_e=0.10\unit{MeV}$. With $m_ec^2=0.511\unit{MeV}$ for the rest energy,

$$
\frac vc=\sqrt{1-\left(\frac{0.511}{0.611}\right)^2}=0.548 .
$$

For $P=0.60$ the coefficient of $\cos\theta$ is $-0.329$. The rate along the spin is $0.67$, opposite to it $1.33$, in units of the unpolarized rate. The counter should see twice as many electrons when the spins point away from it as when they point towards it. This is not a small correction that needs great precision; the difficulty lay entirely in polarizing the nuclei and in getting the slow electrons out without scattering.

At the maximum energy $v/c=0.787$. With full polarization the ratio would be $1.787/0.213=8.4$.

## Checks

- **Dimensions.** $A$, $P$, $v/c$ and $W$ are pure numbers.
- **Slow electrons.** For $v\to0$ the asymmetry vanishes. A particle at rest has no direction of motion, so handedness has no meaning for it.
- **Total rate.** The average of $\cos\theta$ over all directions is zero. The spectrum and half-life computed for beta decay are unaffected, which is why the violation remained hidden.
- **No polarization.** For $P=0$ the electrons are isotropic. They still have an average helicity $-v/c$, another pseudoscalar, which later experiments measured.

## Common mistakes and limits

- **Saying that the experiment showed electrons "prefer down".** The direction that matters is the nuclear spin. When the field is reversed, the electrons reverse too, so no direction in space is special.
- **Concluding that nuclei have no definite parity.** Nuclear states are formed by the strong and electromagnetic forces, which respect parity. The effect of the weak force on them is tiny.
- **Assuming $A=-1$ for every beta decay.** It holds in an allowed decay with electron emission when the nuclear spin decreases by one; for positrons the sign is reversed. In the decay of the free neutron, Fermi and Gamow-Teller transitions interfere, and $A$ is only about $-0.12$.
- **Confusing helicity and chirality.** Helicity refers to spin and motion. Chirality is the property selected by the weak interaction. They coincide only at the speed of light, hence the factor $v/c$.
- **Expecting antimatter to behave identically.** The mirror image does not exist for cobalt-60, but it describes well what *anti*-cobalt would do: emit positrons along its spin. The asymmetry therefore violates also the symmetry between particles and antiparticles. The two operations combined are nearly, though not exactly, a symmetry.

## Connections

The calculation uses the allowed approximation and the Gamow-Teller transitions of [beta decay](beta-decay.md). Fermi's original interaction respected parity; the corrected form, known as *V minus A*, couples only to left-handed particles and right-handed antiparticles, and is built into the modern theory of the [weak interaction](../../particle-physics/overview/particles-and-interactions.md). The parity assigned to individual particles is discussed under [intrinsic parity](../../particle-physics/symmetries/intrinsic-parity.md).
