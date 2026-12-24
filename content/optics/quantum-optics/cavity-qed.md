---
id: optics/quantum-optics/cavity-qed
title: Cavity quantum electrodynamics
summary: Atoms strongly coupled to cavity modes, altering emission and enabling control of single photons.
prerequisites: [optics/quantum-optics/jaynes-cummings-model, optics/lasers/optical-resonators]
tags: [quantum-optics, cavity-qed, purcell-effect, strong-coupling, cooperativity, single-photons]
aliases: [elettrodinamica quantistica in cavità, effetto Purcell]
references:
  - title: Cavity quantum electrodynamics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cavity_quantum_electrodynamics
    license: CC-BY-SA-4.0
    note: Checked the 2012 Nobel Prize to Haroche and Wineland, that Haroche's half was for cavity QED and the control of photons, and the link with the Jaynes-Cummings model and vacuum Rabi oscillations.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

How long does an excited atom live? Tables give a number, as if it were a property of the atom. It is not. An atom emits because it is coupled to the modes of the field around it, and the modes can be changed. Between two good mirrors, tuned to the frequency of the atom, there is one mode with which the atom interacts much more than with any other. It may then emit faster than in free space, or slower, or it may take back its own photon again and again.

Cavity quantum electrodynamics studies these effects. What decides between them is a race among three rates: how fast atom and mode exchange a quantum, how fast the photon escapes through the mirrors, and how fast the atom emits out of the side. The picture to keep in mind is a ball exchanged between two players in a room with a hole in the floor. If they are quick, the ball passes many times before it is lost. If they are slow, it goes through the hole at the first pass, and the room only makes it disappear sooner.

## Three rates

One two-level atom sits in a cavity with one mode of angular frequency $\omega$, in resonance with it. All rates are in $\mathrm{s^{-1}}$.

- $g$, the **coupling** of the [Jaynes-Cummings model](jaynes-cummings-model.md). For an atom at an antinode with its dipole along the field, $g = d\sqrt{\omega/(\hbar\varepsilon_0V)}$, where $d$ is the dipole element and $V$ the volume that makes the field energy correct for a standing wave.
- $\kappa$, the decay rate of the *energy* of the cavity. It is the inverse of the [photon lifetime](../lasers/optical-resonators.md), and $\kappa = \omega/Q$ with $Q$ the quality factor.
- $\gamma$, the rate of spontaneous emission into all the other modes. If the mirrors cover a small part of the directions around the atom, it is practically the rate in free space.

**Equations of motion.** Start with one excitation at most. Let $c_e$ be the amplitude of $|e,0\rangle$ and $c_1$ that of $|g,1\rangle$, in the frame rotating at $\omega$. Their coupling is $g$, and each probability alone decays at the rate $\gamma$ or $\kappa$, so each amplitude at half of it:

$$
\dot c_e = -\frac\gamma2c_e - ig\,c_1, \qquad \dot c_1 = -\frac\kappa2c_1 - ig\,c_e .
$$

When a photon is lost the state becomes $|g,0\rangle$, which is inert, so these two equations contain all that is needed. Trying $e^{\lambda t}$ gives $(\lambda+\gamma/2)(\lambda+\kappa/2) + g^2 = 0$, that is

$$
\lambda_\pm = -\frac{\kappa+\gamma}4 \pm \sqrt{\left(\frac{\kappa-\gamma}4\right)^2 - g^2} .
$$

The sign under the root separates two behaviours.

## Strong coupling: the photon comes back

If $g > |\kappa-\gamma|/4$ the root is imaginary. The amplitudes oscillate at a frequency close to $g$ while they decay at $(\kappa+\gamma)/4$. The probability of finding the atom excited shows vacuum Rabi oscillations of angular frequency about $2g$, under an envelope $e^{-(\kappa+\gamma)t/2}$: on average, the excitation spends half its time in the atom and half in the field. To see several oscillations one needs the stricter condition

$$
g \gg \kappa,\ \gamma ,
$$

which is what is usually meant by **strong coupling**.

**In the spectrum.** Send a weak probe, with detuning $\delta$ from the common resonance, through the cavity. In the steady state the atomic amplitude is $c_e = -ig\,c_1/(\gamma/2 - i\delta)$; inserted in the equation of the field with a constant drive, it gives a transmission, relative to the peak of the empty cavity,

$$
\mathcal T(\delta) = \left|\frac{\kappa/2}{\kappa/2 - i\delta + \dfrac{g^2}{\gamma/2 - i\delta}}\right|^2 .
$$

The single peak of the empty cavity divides into two, near $\delta = \pm g$, the dressed states of the first pair, each of width $(\kappa+\gamma)/2$. A single atom, much too small to cast a shadow, moves the resonance of the entire cavity.

![Left: probability that the atom is still excited, against time in units of the free lifetime. In free space it decays exponentially; with weak coupling it decays faster; with strong coupling it oscillates. Right: transmission of a weak probe through the optical cavity of the worked example, without atoms (dashed) and with one atom (solid), against the detuning in frequency. The atom replaces the central peak with two peaks at plus and minus 35 MHz.](../../../figures/optics/quantum-optics/cavity-qed-regimes.svg)

## Weak coupling: the Purcell effect

Suppose instead that the cavity loses its photon quickly, $\kappa \gg g, \gamma$. Then $c_1$ follows $c_e$ without delay. Setting $\dot c_1 \approx 0$, $c_1 = -(2ig/\kappa)c_e$, and

$$
\dot c_e = -\left(\frac\gamma2 + \frac{2g^2}\kappa\right)c_e .
$$

The probability $|c_e|^2$ decays exponentially at the total rate $\gamma + 4g^2/\kappa$. The cavity has opened a new channel. Its strength relative to emission in free space is

$$
C = \frac{4g^2}{\kappa\gamma} ,
$$

called the **cooperativity**. (Other definitions differ by a factor.) The fraction of photons that go into the cavity mode is $C/(1+C)$.

**Purcell's formula.** Insert $g^2 = d^2\omega/(\hbar\varepsilon_0V)$, $\kappa = \omega/Q$ and the free-space rate for a dipole of this strength, $\gamma = \omega^3d^2/(3\pi\varepsilon_0\hbar c^3)$, the Einstein coefficient of the transition. The dipole cancels:

$$
C = \frac{4d^2Q}{\hbar\varepsilon_0V}\cdot\frac{3\pi\varepsilon_0\hbar c^3}{\omega^3d^2} = \frac{12\pi c^3Q}{\omega^3V} = \frac{3}{4\pi^2}\,\frac{Q\lambda^3}{V_\text{eff}}, \qquad V_\text{eff} = \frac V2 ,
$$

where $\omega = 2\pi c/\lambda$. The effective volume $V_\text{eff}$ is the integral of the squared field profile normalized to 1 at its maximum; for a standing wave the average of $\sin^2kz$ provides the factor $\tfrac12$. In this regime the ratio is known as the **Purcell factor**, after Edward Purcell, who pointed out the effect in 1946. It depends only on the cavity. It requires exact resonance, an atomic line narrower than that of the cavity, and an atom at the maximum of the field.

**Inhibition.** The opposite is also possible. If the walls enclose the atom and no mode exists at its frequency, there is nothing to emit into and the decay slows down. This occurs between conducting plates closer than $\lambda/2$, for a dipole parallel to them.

## Worked examples

**An optical cavity.** Two mirrors at $L = 42\unit{\mu m}$, with a finesse $\mathcal F = 4.3\times10^5$, hold a mode of waist $w_0 = 23\unit{\mu m}$ at $\lambda = 852\unit{nm}$. The atom, similar to caesium, has $\gamma/2\pi = 5.2\unit{MHz}$.

- The free-space formula gives $d = 2.68\times10^{-29}\unit{C\,m}$. A Gaussian standing wave has $V_\text{eff} = \pi w_0^2L/4$, so $V = 3.5\times10^{-14}\unit{m^3}$ and $g/2\pi = 35\unit{MHz}$.
- The linewidth is $c/(2L\mathcal F)$, and $\kappa/2\pi = 8.3\unit{MHz}$.
- $g$ is several times larger than $\kappa$ and $\gamma$: strong coupling. The excitation returns to the atom after $\pi/g = 14\unit{ns}$, before the photon lifetime $1/\kappa = 19\unit{ns}$ has passed.
- $C = 114$. A probe in exact resonance has $\mathcal T = 1/(1+C)^2 = 7.5\times10^{-5}$: one atom blocks a cavity that would be transparent.

**A microwave cavity.** For atoms in highly excited states near $50\unit{GHz}$, take $g/2\pi = 25\unit{kHz}$, a photon lifetime of $0.1\unit{s}$ and an atomic lifetime of $30\unit{ms}$, values typical of the best superconducting cavities. Although $g$ is a thousand times smaller than in the optical case, $C \approx 3\times10^8$. The losses are what matters.

**An emitter in a semiconductor.** In a medium of index $n$ the formula holds with $\lambda/n$ in place of $\lambda$. With $Q = 5000$ and $V_\text{eff} = 10(\lambda/n)^3$ the Purcell factor is 38. If emission into other modes keeps its free value, $97\%$ of the photons go into the cavity mode, and from there into a beam.

## Control of single photons

**Blockade.** The dressed levels are not equally spaced. If a laser is tuned to the lower state of the first pair, $\hbar(\omega-g)$, a second photon would have to reach the lower state of the second, at $2\hbar\omega - \sqrt2\,\hbar g$. The missing energy is $(2-\sqrt2)\hbar g = 0.59\,\hbar g$. In the optical example it corresponds to $21\unit{MHz}$, about three linewidths. While one photon is inside, the next is largely kept out, and the transmitted light is antibunched.

**Counting without absorbing.** With the atom detuned by $\Delta$ from the cavity, energy is not exchanged, but each photon shifts the atomic transition by $2g^2/\Delta$. An atom that crosses the cavity carries away in its phase the information on the number of photons. This was developed by the group of Serge Haroche, who shared the 2012 Nobel Prize in physics with David Wineland for the control of individual quantum systems.

**Sources.** Fast emission into one well-defined mode is what a source of single photons needs.

## Checks and limiting cases

- **Perfect cavity.** For $\kappa = \gamma = 0$, $\lambda_\pm = \pm ig$: the Jaynes-Cummings oscillation.
- **No coupling.** For $g = 0$ the atom decays at $\gamma$.
- **Exact against approximate.** For $\kappa \gg g,\gamma$ expand the root: $\lambda_+ \approx -\gamma/2 - 2g^2/(\kappa-\gamma)$, which tends to the Purcell result.
- **Dimensions.** $Q\lambda^3/V$ and $C$ are pure numbers.

## Common mistakes and limits

- **Mixing full and half widths.** Many papers call $\kappa$ and $\gamma$ the decay rates of the *amplitudes*, half of those used here. In their symbols the cooperativity of this page is $g^2/\kappa\gamma$; some define it as half of that, $g^2/2\kappa\gamma$.
- **Thinking that the cavity changes the atom.** The dipole $d$ is the same. What changes is the density of modes at the atomic frequency.
- **Taking a large $C$ for strong coupling.** A cavity with $\kappa \gg g$ may have $C \gg 1$ without any oscillation.
- **Using Purcell's formula without limit.** It holds only while $4g^2/\kappa \ll \kappa$. Beyond this the photon returns, and the rate stops growing with $Q$.
- **Forgetting the position.** $g$ varies as $|\sin kz|$ and with the distance from the axis. An atom that moves sees a varying coupling.

## Connections

The page adds the losses of [optical resonators](../lasers/optical-resonators.md) to the [Jaynes-Cummings model](jaynes-cummings-model.md). The rate $\gamma$ is one of the [Einstein coefficients](../lasers/einstein-coefficients.md), shown here to depend on the surroundings. Antibunching in transmission is measured as in *photon correlations*. *Photonic crystals* supply cavities with volumes of the order of the cube of the wavelength.
