---
id: optics/quantum-optics/jaynes-cummings-model
title: Jaynes-Cummings model
summary: A two-level atom coupled to a single quantized field mode, with vacuum Rabi oscillations.
prerequisites: [optics/quantum-optics/fock-states]
tags: [quantum-optics, jaynes-cummings, rabi-oscillations, dressed-states, two-level-atom, collapse-and-revival]
aliases: [modello di Jaynes-Cummings, oscillazioni di Rabi del vuoto]
references:
  - title: Jaynes–Cummings model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Jaynes%E2%80%93Cummings_model
    license: CC-BY-SA-4.0
    note: Checked the 1963 article, the assumptions (one mode, two levels, rotating-wave approximation, no losses) and the 1987 observation of revivals by Rempe, Walther and Klein with a one-atom maser.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An excited atom in empty space emits a photon, and the photon goes away for ever. Close the same atom in a box with perfect mirrors that can hold only one pattern of light, and the photon has nowhere to go. It stays in the box until the atom absorbs it again, emits it again, and so on. Emission becomes *reversible*. The energy swings between atom and field like the motion between two pendulums connected by a weak spring.

This is the simplest problem in which matter and light are both treated by quantum mechanics: one atom, two levels, one mode. Edwin Jaynes and Fred Cummings studied it in 1963, and it can be solved exactly. The picture to keep in mind is a shuttle that carries exactly one quantum, from atom to field and back. Its frequency depends on how many photons are already present, and it does not vanish when there are none.

## The Hamiltonian

The atom has a ground state $|g\rangle$ and an excited state $|e\rangle$ separated by the energy $\hbar\omega_0$. The operators $\sigma_+ = |e\rangle\langle g|$ and $\sigma_- = |g\rangle\langle e|$ raise and lower it, and $\sigma_z = |e\rangle\langle e| - |g\rangle\langle g|$. The field is one mode of angular frequency $\omega$ with operators $a$, $a^\dagger$ and number states $|n\rangle$. With the zero-point energy left out, the energy without coupling is

$$
H_0 = \hbar\omega\,a^\dagger a + \tfrac12\hbar\omega_0\sigma_z .
$$

**The coupling.** An atom much smaller than the wavelength has the energy $-d_\text{op}E$ in an electric field, where $d_\text{op}$ is the component of its dipole along the field. A state of definite parity has no mean dipole, so $d_\text{op}$ only connects the two levels: $d_\text{op} = d\,(\sigma_+ + \sigma_-)$, with $d = |\langle e|d_\text{op}|g\rangle|$ in $\mathrm{C\,m}$. For the standing wave of [field quantization](field-quantization.md), $E = \mathcal E_0(a+a^\dagger)\sin kz$ with $\mathcal E_0 = \sqrt{\hbar\omega/(\varepsilon_0V)}$. Choosing the phase of $|e\rangle$ so that the sign is positive,

$$
H_\text{int} = \hbar g\,(\sigma_+ + \sigma_-)(a + a^\dagger), \qquad g = \frac{d\,\mathcal E_0}{\hbar}\,|\sin kz| = d\,\sqrt{\frac{\omega}{\hbar\varepsilon_0V}}\;|\sin kz| .
$$

The **coupling** $g$ is an angular frequency, in $\mathrm{s^{-1}}$. It is large for a large dipole and a small cavity.

**Rotating-wave approximation.** Without coupling, $a$ evolves as $e^{-i\omega t}$ and $\sigma_-$ as $e^{-i\omega_0t}$. So $\sigma_+a$ and $\sigma_-a^\dagger$ vary at the slow frequency $\omega - \omega_0$, while $\sigma_+a^\dagger$ and $\sigma_-a$ vary at $\omega + \omega_0$. The latter create or destroy two excitations together. If $\omega \approx \omega_0$ and the coupling is weak, $g\sqrt{n+1} \ll \omega$ for the photon numbers present, they average out before having any effect, and are dropped:

$$
H = \hbar\omega\,a^\dagger a + \tfrac12\hbar\omega_0\sigma_z + \hbar g\left(\sigma_+a + \sigma_-a^\dagger\right) .
$$

This is the **Jaynes-Cummings Hamiltonian**. The atom goes up by absorbing a photon and down by emitting one.

## Exact solution

The number of excitations, photons plus 1 if the atom is excited, does not change. So $|e,n\rangle$ is coupled only to $|g,n+1\rangle$, and the state $|g,0\rangle$ to nothing. The infinite problem breaks into $2\times2$ blocks. The coupling element follows from $a^\dagger|n\rangle = \sqrt{n+1}|n+1\rangle$: $\langle g,n+1|H|e,n\rangle = \hbar g\sqrt{n+1}$. With the **detuning** $\Delta = \omega_0 - \omega$, the block on $|e,n\rangle$, $|g,n+1\rangle$ is

$$
H_n = \hbar\omega\left(n+\tfrac12\right) + \frac\hbar2\begin{pmatrix}\Delta & 2g\sqrt{n+1}\\ 2g\sqrt{n+1} & -\Delta\end{pmatrix} .
$$

The square of the last matrix is $[\Delta^2 + 4g^2(n+1)]$ times the identity, so its eigenvalues are plus and minus the square root:

$$
E_{\pm,n} = \hbar\omega\left(n+\tfrac12\right) \pm \tfrac12\hbar\Omega_n, \qquad \Omega_n = \sqrt{\Delta^2 + 4g^2(n+1)} .
$$

The eigenstates are called **dressed states**. On resonance, $\Delta = 0$, they are

$$
|\pm,n\rangle = \frac{|e,n\rangle \pm |g,n+1\rangle}{\sqrt2} ,
$$

atom and field in equal parts, separated by $2\hbar g\sqrt{n+1}$. The steps of the ladder are no longer equal.

**Time evolution.** Let the atom start excited with $n$ photons. Call $M$ the $2\times2$ matrix above. Since $M^2 = \Omega_n^2$, the power series of the exponential gives

$$
e^{-iMt/2} = \cos\frac{\Omega_nt}2 - \frac{iM}{\Omega_n}\sin\frac{\Omega_nt}2 ,
$$

apart from a common phase. Its off-diagonal element is the amplitude for $|g,n+1\rangle$, so the probability of having emitted is

$$
P_g(t) = \frac{4g^2(n+1)}{\Omega_n^2}\,\sin^2\frac{\Omega_nt}2 .
$$

These are **Rabi oscillations**. On resonance the exchange is complete, with angular frequency $2g\sqrt{n+1}$.

**In the vacuum.** For $n = 0$ the oscillation continues at the frequency $2g$. No field is present at the start, but the coupling to the empty mode is enough. An atom that starts in $|g\rangle$ in the empty cavity does nothing.

![Left: energies on resonance. Dashed: atom and field without coupling, where the states with the same number of excitations coincide. Solid: with coupling each pair splits, by an amount that grows as the square root of n + 1; the splitting is enlarged with respect to the spacing of the pairs. Right: probability that the atom is excited. In an empty cavity it oscillates for ever; in a coherent field it stops, stays at one half, and then revives.](../../../figures/optics/quantum-optics/jaynes-cummings-ladder-and-revival.svg)

## A field with many photon numbers: collapse and revival

If the field is a superposition or a mixture of number states with probabilities $P(n)$, each number oscillates on its own. On resonance

$$
P_e(t) = \tfrac12\left[1 + \sum_nP(n)\cos\left(2g\sqrt{n+1}\,t\right)\right] .
$$

Consider a *coherent state*, the state that most resembles a classical wave. It has Poisson statistics, with variance equal to the mean $\bar n$, here taken much larger than 1.

**Collapse.** Near the mean, $2g\sqrt{n+1} \approx 2g\sqrt{\bar n} + (g/\sqrt{\bar n})(n-\bar n)$. The phases of the different terms spread. For a Gaussian distribution of variance $\bar n$, the average of $\cos$ is multiplied by $\exp[-\tfrac12(gt/\sqrt{\bar n})^2\bar n] = e^{-g^2t^2/2}$. The oscillation falls to $1/e$ of its initial size at $t_c \approx \sqrt2/g$, whatever $\bar n$.

**Revival.** The photon number is an integer. So neighbouring terms differ in phase by $gt/\sqrt{\bar n}$, and when this reaches $2\pi$ they are all in step again:

$$
t_r \approx \frac{2\pi\sqrt{\bar n}}g .
$$

The revival is incomplete, because $\sqrt n$ is not exactly linear. It is direct evidence that the field is made of discrete quanta: a continuous distribution of classical amplitudes would collapse and never revive. Rempe, Walther and Klein observed revivals in 1987 with single atoms crossing a microwave cavity.

## Large detuning

If $|\Delta| \gg 2g\sqrt{n+1}$, almost no energy is exchanged, but the levels move. Expanding the root, $\tfrac12\Omega_n \approx \tfrac12|\Delta| + g^2(n+1)/|\Delta|$. So $|e,n\rangle$ is shifted by $+\hbar g^2(n+1)/\Delta$, and $|g,n\rangle$ by $-\hbar g^2n/\Delta$. Each photon changes the energy of the atomic transition by

$$
\delta E = \frac{2\hbar g^2}{\Delta} ,
$$

and there is a constant part $\hbar g^2/\Delta$ even with no photons. Seen from the other side, the frequency of the cavity is $\omega + g^2/\Delta$ or $\omega - g^2/\Delta$ according to the state of the atom. The number of photons can be read without absorbing any.

## Worked example: an atom in a microwave cavity

Take $g/2\pi = 25\unit{kHz}$, the order of magnitude for highly excited atoms in superconducting cavities near $50\unit{GHz}$. Then $g/\omega = 5\times10^{-7}$, and the rotating-wave approximation is excellent.

- **Empty cavity, resonance.** The excitation returns to the atom with the period $\pi/g = 20\unit{\mu s}$. If the atom leaves after $10\unit{\mu s}$, it has left exactly one photon. After $5\unit{\mu s}$ the state is $(|e,0\rangle - i|g,1\rangle)/\sqrt2$, in which atom and field are entangled.
- **Ten photons.** In the state $|n=10\rangle$ the period is $\sqrt{11}$ times shorter, $6.0\unit{\mu s}$.
- **Coherent field, $\bar n = 10$.** The oscillation falls to $1/e$ in $\sqrt2/g = 9.0\unit{\mu s}$. The formula puts the revival at $126\unit{\mu s}$; the exact sum has its largest oscillation at about $133\unit{\mu s}$.
- **Detuning $\Delta/2\pi = 250\unit{kHz}$, no photons.** The probability of emission never exceeds $4g^2/(\Delta^2+4g^2) = 3.8\%$. Each photon shifts the atomic frequency by $2g^2/(2\pi\Delta) = 5\unit{kHz}$, enough to turn the phase of a superposition of $|g\rangle$ and $|e\rangle$ by $\pi$ in $100\unit{\mu s}$.

## Checks and limiting cases

- **No coupling.** For $g \to 0$, $\Omega_n = |\Delta|$ and the energies are those of $H_0$.
- **Classical limit.** For $\bar n \gg 1$ the frequency is $2g\sqrt{\bar n} = d\,(2\mathcal E_0\sqrt{\bar n})/\hbar$ at an antinode. The quantity in brackets is the amplitude of the classical wave with the same energy, so this is the Rabi frequency $dE_\text{max}/\hbar$ of an atom in a classical field. The collapse time stays $\sqrt2/g$, but contains more and more oscillations.
- **Dimensions.** $d\,\mathcal E_0$ is $\mathrm{C\,m\cdot V/m} = \mathrm J$, and divided by $\hbar$ is $\mathrm{s^{-1}}$.

## Common mistakes and limits

- **Mixing $g$ and $2g$.** The energy splitting is $2\hbar g$ and the *probability* oscillates at $2g$, the amplitude at $g$. Some authors call $2g$ the vacuum Rabi frequency, others $g$.
- **Saying that the vacuum field pushes the atom.** The mean field is zero, and there is no exchange of energy unless atom or field is excited.
- **Reading the collapse as a loss.** The model has no dissipation. Coherence is hidden in the correlations between atom and field, and comes back.
- **Forgetting the losses.** In reality the photon escapes through the mirrors, and the atom emits in other directions. The oscillation is visible only if $g$ exceeds these rates.
- **Using it for very strong coupling.** When $g$ is a sizable fraction of $\omega$ the discarded terms matter, and the number of excitations is not conserved.

## Connections

The model couples the ladder of [Fock states](fock-states.md) to one atom. The emission it describes is the reversible counterpart of the irreversible *spontaneous emission* into free space. *Coherent states* provide the field that collapses and revives. *Cavity quantum electrodynamics* adds the losses, and shows when the oscillation survives and when it becomes a faster decay.
